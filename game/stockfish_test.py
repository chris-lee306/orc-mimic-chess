import chess, chess.engine
board = chess.Board()
engine = chess.engine.SimpleEngine.popen_uci(r"C:\dev\stockfish\stockfish.exe")
move = engine.play(board, chess.engine.Limit(time=0.1)).move
print(move)
engine.quit()