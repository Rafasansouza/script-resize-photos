import time
from PIL import Image
import os

# Caminho da pasta com as imagens originais
input_folder = "C:/Users/lucia/Documents/Python Scripts/Fotos-Funcionarios"
# Caminho da pasta onde as imagens redimensionadas serão salvas
output_folder = "C:/Users/lucia/Documents/Python Scripts/Fotos-Redimensionadas"

# Tamanho padrão para as imagens (largura x altura)
target_size = (250, 300)  # Ajuste conforme necessário

# Criar a pasta de saída, se não existir
os.makedirs(output_folder, exist_ok=True)

# Função para redimensionar e salvar imagens
def resize_images(input_folder, output_folder, size, batch_size=200, wait_time=0):
    count = 0  # Contador de imagens processadas

    for filename in os.listdir(input_folder):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        try:
            with Image.open(input_path) as img:
                # Converte para RGB caso não esteja
                img = img.convert("RGB")
                # Redimensiona para o tamanho desejado
                img_resized = img.resize(size, Image.Resampling.LANCZOS)
                # Salva a imagem redimensionada
                img_resized.save(output_path, format="JPEG", quality=80)
                print(f"Imagem {filename} redimensionada com sucesso.")
            
            # Incrementa o contador
            count += 1
            
            # Aguarda após processar cada lote de 200 imagens
            if count % batch_size == 0:
                print(f"Aguardando {wait_time} segundos para o próximo lote...")
                time.sleep(wait_time)
        
        except Exception as e:
            print(f"Erro ao processar a imagem {filename}: {e}")

# Executar a função
resize_images(input_folder, output_folder, target_size)
