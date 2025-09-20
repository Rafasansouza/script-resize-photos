import pandas as pd
from PIL import Image
import io
import base64
 
# Função para redimensionar a imagem
def redimensionar_base64(base64_string, largura=250, altura=300):
    # Decodifica a string base64 para imagem
    imagem_bytes = base64.b64decode(base64_string.split(',')[1])  # Remove a parte do tipo de imagem
    imagem = Image.open(io.BytesIO(imagem_bytes))
 
    # Redimensiona a imagem
    imagem_redimensionada = imagem.resize((largura, altura))
 
    # Converte a imagem redimensionada de volta para base64
    buffer = io.BytesIO()
    imagem_redimensionada.save(buffer, format="JPEG")
    nova_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
 
    # Retorna a imagem redimensionada em base64
    return f"data:image/jpeg;base64,{nova_base64}"
 
# Suponha que seu dataframe seja algo assim:
# dataset = pd.DataFrame({'CODINTFUNC': [1, 2], 'Fotos': ['string_base64_1', 'string_base64_2']})
 
# Aplica a função de redimensionamento à coluna 'BASE64.IMAGEM' do seu dataset
dataset['IMAGEM.REDIMENSIONADA'] = dataset['Fotos'].apply(lambda x: redimensionar_base64(x, largura=250, altura=300))
 
# Exibe o dataset com a nova coluna
print(dataset)