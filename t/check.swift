import Foundation
import ImageIO
import CoreGraphics
import UniformTypeIdentifiers
let tag = CommandLine.arguments[1]
for f in CommandLine.arguments.dropFirst(2) {
  guard let s = CGImageSourceCreateWithURL(URL(fileURLWithPath: f) as CFURL, nil) else { print(f, "NO SOURCE"); continue }
  let n = CGImageSourceGetCount(s)
  let p = CGImageSourceCopyPropertiesAtIndex(s, 0, nil) as? [String: Any] ?? [:]
  var sums: [Int] = []
  for i in Set([0, n/3, 2*n/3]).sorted() {
    guard let im = CGImageSourceCreateImageAtIndex(s, i, nil) else { print(f, "frame", i, "FAILED"); continue }
    let c = CGContext(data: nil, width: 400, height: 165, bitsPerComponent: 8, bytesPerRow: 1600, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    c.interpolationQuality = .high; c.draw(im, in: CGRect(x: 0, y: 0, width: 400, height: 165))
    let b = c.data!.bindMemory(to: UInt8.self, capacity: 1600*165); var t = 0; for k in 0..<(1600*165) { t += Int(b[k]) }; sums.append(t)
    let name = URL(fileURLWithPath: f).deletingPathExtension().lastPathComponent
    let u = URL(fileURLWithPath: "shots/\(tag)-io-\(name)-\(i).png")
    if let d = CGImageDestinationCreateWithURL(u as CFURL, UTType.png.identifier as CFString, 1, nil) { CGImageDestinationAddImage(d, c.makeImage()!, nil); CGImageDestinationFinalize(d) }
  }
  print("IMAGEIO", f, "type", CGImageSourceGetType(s) as String? ?? "?", "frames", n, "alpha", p["HasAlpha"] ?? "-", "sums", sums)
}
