import asyncio
import cv2
from aiortc import RTCPeerConnection
from aiortc.contrib.signaling import TcpSocketSignaling


class VideoReceiver:
    def __init__(self):
        self.track = None

    async def receive_track(self, track):
        self.track = track
        print("Client : réception de la vidéo...")
        while True:
            frame = await asyncio.wait_for(track.recv(), timeout=5.0)
            img = frame.to_ndarray(format="bgr24")
            cv2.imshow("WebRTC Client", img)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        cv2.destroyAllWindows()


async def stream(connection, signaling, video_receiver):
    await signaling.connect()

    @connection.on("track")
    def on_track(track):
        asyncio.create_task(video_receiver.receive_track(track))

    # Envoyer l'offre au serveur
    offer = await signaling.receive()
    await connection.setRemoteDescription(offer)

    answer = await connection.createAnswer()
    await connection.setLocalDescription(answer)
    await signaling.send(connection.localDescription)

    print("waiting for connection")
    while connection.connectionState != "connected":
        await asyncio.sleep(1)

    print("connected, waiting for frames...")
    await asyncio.sleep(100)




    #await connection.setLocalDescription(offer)
    #await signaling.send(connection.localDescription)

    # Recevoir la réponse du serveur
    #answer = await signaling.receive()
    #await connection.setRemoteDescription(answer)

    #print("Client : connexion établie, streaming en cours...")

    #try:
    #    while True:
    #        await asyncio.sleep(1)
    #finally:
    await signaling.close()
    await connection.close()


async def main():
    server_ip = "127.0.0.1"
    server_port = 9999

    signaling = TcpSocketSignaling(server_ip, server_port)
    pc = RTCPeerConnection()
    video_receiver = VideoReceiver()

    await stream(pc, signaling, video_receiver)


if __name__ == "__main__":
    asyncio.run(main())
