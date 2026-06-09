from concurrent import futures
import grpc
import luta_pb2
import luta_pb2_grpc
import random

class FightEngineServicer(luta_pb2_grpc.FightEngineServicer):
    
    def MatchStream(self, request_iterator, context):
        print("[Servidor] Jogador conectado. ROUND 1... FIGHT!")
        
        player_hp = 100
        enemy_hp = 100
        distance = 3.0 
        
        yield luta_pb2.GameState(
            player_hp=player_hp, enemy_hp=enemy_hp, distance=distance,
            narrative="A luta começou! Comandos: [frente], [tras], [soco], [chute].",
            match_over=False
        )
        
        for input_data in request_iterator:
            comando = input_data.command.strip().lower()
            narrativa = ""
            
            if comando == "frente":
                distance = max(0.0, distance - 1.0)
                narrativa = "Você avançou (Dash forward)."
            elif comando == "tras":
                distance += 1.0
                narrativa = "Você recuou (Backdash)."
                
            elif comando == "soco":
                if distance <= 1.0: 
                    dano = 10
                    enemy_hp -= dano
                    narrativa = f"Soco conectou! (Hit) -{dano} HP no inimigo."
                else:
                    narrativa = "Soco pegou no vento (Whiff)... O inimigo está longe."
            
            elif comando == "chute":
                if distance <= 2.0: 
                    dano = 15
                    enemy_hp -= dano
                    narrativa = f"Chute conectou! (Hit) -{dano} HP no inimigo."
                else:
                    narrativa = "Chute pegou no vento (Whiff)..."
            else:
                narrativa = "Comando inválido."

            if distance <= 2.0 and random.choice([True, False]) and enemy_hp > 0:
                dano_inimigo = 12
                player_hp -= dano_inimigo
                narrativa += f"\n[!] O inimigo contra-atacou! Você perdeu {dano_inimigo} HP."

            if player_hp <= 0:
                yield luta_pb2.GameState(
                    player_hp=0, enemy_hp=enemy_hp, distance=distance,
                    narrative=f"{narrativa}\nK.O.! VOCÊ PERDEU!",
                    match_over=True
                )
                break
            elif enemy_hp <= 0:
                yield luta_pb2.GameState(
                    player_hp=player_hp, enemy_hp=0, distance=distance,
                    narrative=f"{narrativa}\nK.O.! VOCÊ VENCEU!",
                    match_over=True
                )
                break
            
            yield luta_pb2.GameState(
                player_hp=player_hp, enemy_hp=enemy_hp, distance=distance,
                narrative=narrativa, match_over=False
            )

def serve():
    worker_pool = futures.ThreadPoolExecutor(max_workers=10)
    server = grpc.server(worker_pool)
    luta_pb2_grpc.add_FightEngineServicer_to_server(FightEngineServicer(), server)
    
    server.add_insecure_port('[::]:50051')
    print("Motor de Luta (Bidirectional) iniciado na porta [::]:50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()