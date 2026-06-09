import grpc
import luta_pb2
import luta_pb2_grpc

def gerar_inputs_jogador():
    while True:
        comando = input("\nSeu golpe: ")
        yield luta_pb2.PlayerInput(command=comando)

def iniciar_partida():
    channel = grpc.insecure_channel('localhost:50051')
    stub = luta_pb2_grpc.FightEngineStub(channel)
    
    print("=== CONECTANDO AO RINGUE ===\n")
    
    try:
        frames_da_luta = stub.MatchStream(gerar_inputs_jogador())
        
        for frame in frames_da_luta:
            print(f"\n{'-'*40}")
            print(f"| SUA VIDA: {frame.player_hp} HP  vs  INIMIGO: {frame.enemy_hp} HP |")
            print(f"| DISTÂNCIA: {frame.distance}m")
            print(f"{'-'*40}")
            print(f"[Ação]: {frame.narrative}")
            
            if frame.match_over:
                print("\n=== FIM DE JOGO ===")
                break
                
    except grpc.RpcError as e:
        print(f"\n[Desconexão]: {e.details()}")

if __name__ == '__main__':
    iniciar_partida()