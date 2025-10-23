import asyncio
import edge_tts
async  def main():
    tts = edge_tts.Communicate("","bn-BD-NabanitaNeural")
    await tts.save("test.mp3")

asyncio.run(main())