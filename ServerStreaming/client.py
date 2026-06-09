import grpc
import ascii_pb2
import ascii_pb2_grpc

def get_ascii_art():
    channel = grpc.insecure_channel('localhost:50051')
    stub = ascii_pb2_grpc.ArtStreamerStub(channel)
    
    request = ascii_pb2.ArtRequest(client_name="Terminal de Visão")
    print(f"Solicitando download do servidor...\n")
    
    try:

        responses = stub.DownloadArt(request)
        
        for response in responses:
            print(response.line_content)
            
        print("\n[Sistema] Download concluído com sucesso.")
            
    except grpc.RpcError as e:
        print(f"\n[Erro na comunicação gRPC]: {e.details()}")

if __name__ == '__main__':
    get_ascii_art()