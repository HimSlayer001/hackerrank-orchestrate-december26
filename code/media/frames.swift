// Extract one JPEG per second from a video: swift frames.swift <video> <outdir>
import AVFoundation
import AppKit

let args = CommandLine.arguments
let asset = AVURLAsset(url: URL(fileURLWithPath: args[1]))
let gen = AVAssetImageGenerator(asset: asset)
gen.appliesPreferredTrackTransform = true
gen.maximumSize = CGSize(width: 480, height: 480)
gen.requestedTimeToleranceBefore = .zero
gen.requestedTimeToleranceAfter = .zero
let dur = CMTimeGetSeconds(asset.duration)
print(String(format: "%.3f", dur))
var t = 0.0
while t < dur {
    if let img = try? gen.copyCGImage(at: CMTime(seconds: t, preferredTimescale: 600), actualTime: nil) {
        let rep = NSBitmapImageRep(cgImage: img)
        let data = rep.representation(using: .jpeg, properties: [.compressionFactor: 0.6])!
        try! data.write(to: URL(fileURLWithPath: String(format: "%@/f_%05d.jpg", args[2], Int(t * 1000))))
    }
    t += 1.0
}
