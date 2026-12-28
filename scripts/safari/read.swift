// The words in a picture, one line each, with the text recognition that comes with macOS.
//     swiftc -O read.swift -o read && ./read shot.png
import Foundation
import Vision

let picture = URL(fileURLWithPath: CommandLine.arguments[1])

func read(_ level: VNRequestTextRecognitionLevel) throws -> [String] {
    let request = VNRecognizeTextRequest()
    request.recognitionLevel = level
    request.recognitionLanguages = ["es-ES", "en-US"]
    request.usesLanguageCorrection = false
    request.usesCPUOnly = true          // a virtual Mac has no graphics card that Vision can use
    try VNImageRequestHandler(url: picture).perform([request])
    return (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }
}

let lines = try (try? read(.accurate)) ?? read(.fast)
print(lines.joined(separator: "\n"))
