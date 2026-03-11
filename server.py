import asyncio
import cv2
from av import VideoFrame
from aiortc import RTCPeerConnection, VideoStreamTrack
from aiortc.contrib.signaling import TcpSocketSignaling


class WebcamVideoStreamTrack(VideoStreamTrack):
    def __init__(self, camera_id):
        super().__init__()
        self.web_cam = cv2.VideoCapture(camera_id)

    async def recv(self):
        ret, frame = self.web_cam.read()
        if not ret:
            await asyncio.sleep(0.01)
            return await self.recv()

        video_frame = VideoFrame.from_ndarray(frame, format="bgr24")
        video_frame.pts, video_frame.time_base = self.next_timestamp()
        return video_frame


async def setup_and_run_server(server_ip, server_port, webcam_id):
    signaling = TcpSocketSignaling(server_ip, server_port)
    pc = RTCPeerConnection()
    pc.addTrack(WebcamVideoStreamTrack(webcam_id))

    await signaling.connect()

    
    offer = await signaling.receive()
    await pc.setRemoteDescription(offer)

    # Créer et envoyer la réponse
    answer = await pc.createAnswer()
    await pc.setLocalDescription(answer)
    await signaling.send(pc.localDescription)

    print("Serveur : streaming en cours...")

    try:
        while True:
            await asyncio.sleep(1)
    finally:
        await signaling.close()
        await pc.close()


async def main():
    ip_address = "127.0.0.1"
    port = 9999
    camera_id = 0
    await setup_and_run_server(ip_address, port, camera_id)


if __name__ == "__main__":
    asyncio.run(main())
