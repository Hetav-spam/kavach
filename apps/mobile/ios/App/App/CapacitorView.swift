import SwiftUI
import UIKit
import Capacitor

// Screenshot protection on iPhone and iPad (docs/runbooks/native-apps.md):
// 1. Banking-app method: the web view lives inside the secure canvas of a password text field. iOS leaves that canvas
//    out of screenshots, screen recordings and mirroring, so captures show a blank area. Not an official API: retest on
//    every iOS release. If the canvas is ever missing, the app still runs and falls back to 2-4.
// 2. While the screen is recorded or mirrored, an opaque cover hides everything.
// 3. In the app switcher, a cover hides the last screen.
// 4. Every screenshot and recording start is sent to the web app ("capture" event), which writes it to the audit log.

public struct CapacitorView: UIViewControllerRepresentable {
    public func makeUIViewController(context: Context) -> ProtectedHostViewController {
        ProtectedHostViewController(bridgeController: KavachBridgeViewController())
    }

    public func updateUIViewController(_ vc: ProtectedHostViewController, context: Context) {}
}

/// Registers the ScreenGuard plugin with this app's bridge.
final class KavachBridgeViewController: CAPBridgeViewController {
    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(ScreenGuardPlugin())
    }
}

/// JavaScript side: `registerPlugin("ScreenGuard").addListener("capture", e => ...)`, e = { kind, active }.
@objc(ScreenGuardPlugin)
final class ScreenGuardPlugin: CAPPlugin, CAPBridgedPlugin {
    let identifier = "ScreenGuardPlugin"
    let jsName = "ScreenGuard"
    let pluginMethods: [CAPPluginMethod] = [CAPPluginMethod(name: "status", returnType: CAPPluginReturnPromise)]

    override func load() {
        let center = NotificationCenter.default
        center.addObserver(self, selector: #selector(screenshot), name: UIApplication.userDidTakeScreenshotNotification, object: nil)
        center.addObserver(self, selector: #selector(captureChanged), name: UIScreen.capturedDidChangeNotification, object: nil)
    }

    @objc func status(_ call: CAPPluginCall) {
        call.resolve(["protected": ProtectedHostViewController.secureLayerActive, "captured": ProtectedHostViewController.isCaptured])
    }

    @objc private func screenshot() {
        notifyListeners("capture", data: ["kind": "screenshot", "active": false])
    }

    @objc private func captureChanged() {
        notifyListeners("capture", data: ["kind": "recording", "active": ProtectedHostViewController.isCaptured])
    }
}

public final class ProtectedHostViewController: UIViewController {
    static var secureLayerActive = false
    static var isCaptured: Bool {
        UIApplication.shared.connectedScenes.compactMap { $0 as? UIWindowScene }.contains { $0.screen.isCaptured }
    }

    private let bridgeController: CAPBridgeViewController
    private let secureField = UITextField()
    private lazy var captureCover = makeCover(text: "Hidden while the screen is recorded or shared")
    private lazy var switcherCover = makeCover(text: nil)

    init(bridgeController: CAPBridgeViewController) {
        self.bridgeController = bridgeController
        super.init(nibName: nil, bundle: nil)
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) is not used") }

    public override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = .systemBackground
        addChild(bridgeController)
        let content: UIView = bridgeController.view
        let holder = secureCanvas() ?? view!
        Self.secureLayerActive = holder !== view
        holder.addSubview(content)
        pin(content, to: holder)
        bridgeController.didMove(toParent: self)

        for cover in [captureCover, switcherCover] {
            view.addSubview(cover)
            pin(cover, to: view)
        }
        let center = NotificationCenter.default
        center.addObserver(self, selector: #selector(updateCaptureCover), name: UIScreen.capturedDidChangeNotification, object: nil)
        center.addObserver(self, selector: #selector(willResign), name: UIApplication.willResignActiveNotification, object: nil)
        center.addObserver(self, selector: #selector(didBecomeActive), name: UIApplication.didBecomeActiveNotification, object: nil)
        updateCaptureCover()
    }

    /// The canvas inside a secure text field: anything placed in it is left out of screen captures.
    private func secureCanvas() -> UIView? {
        secureField.isSecureTextEntry = true
        secureField.isUserInteractionEnabled = false
        guard let canvas = secureField.subviews.first else { return nil }
        canvas.subviews.forEach { $0.removeFromSuperview() }
        canvas.isUserInteractionEnabled = true
        canvas.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(canvas)
        pin(canvas, to: view)
        return canvas
    }

    @objc private func updateCaptureCover() {
        captureCover.isHidden = !Self.isCaptured
    }

    @objc private func willResign() { switcherCover.isHidden = false }
    @objc private func didBecomeActive() { switcherCover.isHidden = true }

    private func makeCover(text: String?) -> UIView {
        let cover = UIView()
        cover.backgroundColor = .systemBackground
        cover.isHidden = true
        if let text {
            let label = UILabel()
            label.text = text
            label.textColor = .secondaryLabel
            label.numberOfLines = 0
            label.textAlignment = .center
            label.translatesAutoresizingMaskIntoConstraints = false
            cover.addSubview(label)
            NSLayoutConstraint.activate([
                label.centerYAnchor.constraint(equalTo: cover.centerYAnchor),
                label.leadingAnchor.constraint(equalTo: cover.leadingAnchor, constant: 32),
                label.trailingAnchor.constraint(equalTo: cover.trailingAnchor, constant: -32),
            ])
        }
        return cover
    }

    private func pin(_ child: UIView, to parent: UIView) {
        child.translatesAutoresizingMaskIntoConstraints = false
        NSLayoutConstraint.activate([
            child.topAnchor.constraint(equalTo: parent.topAnchor),
            child.bottomAnchor.constraint(equalTo: parent.bottomAnchor),
            child.leadingAnchor.constraint(equalTo: parent.leadingAnchor),
            child.trailingAnchor.constraint(equalTo: parent.trailingAnchor),
        ])
    }
}
