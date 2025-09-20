import Image
import io
import base64

def redimensionar_imagem(imagem_bytes: bytes, largura: int, altura: int) -> str:
    imagem = Image.open(io.BytesIO(imagem_bytes))
    imagem_redimensionada = imagem.resize((largura, altura))
    buffer = io.BytesIO()
    imagem_redimensionada.save(buffer, format="JPEG")
    nova_base64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{nova_base64}"

# # Suponha que seu dataframe seja algo assim:
# dataset = pd.DataFrame({'CODINTFUNC': [1, 2], 'Fotos': ['string_base64_1', 'string_base64_2']})
# # Aplica a função de redimensionamento à coluna 'BASE64.IMAGEM' do seu dataset
 
# dataset['IMAGEM.REDIMENSIONADA'] = dataset['Fotos'].apply(lambda x: redimensionar_imagem(x, largura=250, altura=300))
# # Exibe o dataset com a nova coluna
 
# print(dataset)