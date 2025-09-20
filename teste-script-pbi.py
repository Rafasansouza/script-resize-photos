import base64
from PIL import Image
from io import BytesIO

# Função para redimensionar imagem em binário e gerar Base64
def resize_image_base64(image_bin, target_size=(256, 256)):
    try:
        # Abre a imagem a partir dos dados binários
        img = Image.open(BytesIO(image_bin))

        # Redimensiona a imagem usando o novo método
        img_resized = img.resize(target_size, Image.Resampling.LANCZOS)

        # Converte a imagem redimensionada para binário
        buffered = BytesIO()
        img_resized.save(buffered, format='JPEG')  # Você pode mudar o formato para PNG ou outro
        img_resized_bin = buffered.getvalue()

        # Gera o Base64 da imagem redimensionada
        base64_string = base64.b64encode(img_resized_bin).decode('utf-8')

        # Retorna a string Base64
        return base64_string

    except Exception as e:
        print(f"Erro: {e}")
        return None

# Caminho para o arquivo de imagem (substitua pelo caminho do seu arquivo)
input_image_path = 'C:/Users/lucia/Documents/Python Scripts/4200.jpg'

# Abrir imagem e testar a função
try:
    with open(input_image_path, 'rb') as image_file:
        image_data = image_file.read()
        resized_base64 = resize_image_base64(image_data)
        if resized_base64:
            print("Base64 da imagem redimensionada:", resized_base64[:100])  # Exibe os primeiros 100 caracteres da string Base64
        else:
            print("Erro ao processar a imagem.")
except Exception as e:
    print(f"Erro ao abrir o arquivo de imagem: {e}")
