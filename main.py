import discord
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="$", intents=intents)
@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def repetir(ctx, *, message:str):
    await ctx.send(message)
    
@bot.command()
async def guardar_imagen(ctx):
    
    if ctx.message.attachments:
        for archivo in ctx.message.attachments:
            nombre_archivo = archivo.filename
            archivo_url = archivo.url
            await archivo.save(f"./{nombre_archivo}")
            await ctx.send(f"Imagen guardada como {nombre_archivo}")
        
    else:
        await ctx.send("No se encontraron imágenes para guardar.")

#Esta línea es importante ya que estamos trayendo la función hecha arriba o sea en el modulo ‘model’ llamada la función como get_class

from model import get_class

# Creamos un nuevo comando para el bot de Discord llamado "analiza"
# Cuando un usuario escriba en el canal !analiza (o el prefijo que use el bot), se ejecutará esta función
@bot.command()
async def analiza(ctx):
    # Verificamos si el usuario envió una imagen o archivo junto con su mensaje
    # ctx.message.attachments es una lista con todos los archivos que subió el usuario (si subió alguno)
    if ctx.message.attachments:

        # Si hay archivos, entramos a este ciclo for para revisar uno por uno
        for attachment in ctx.message.attachments:

            # Guardamos el nombre del archivo en una variable llamada file_name
            file_name = attachment.filename  # Ejemplo: "foto1.jpg"

            # Guardamos la URL (enlace de internet) del archivo, aunque no la usamos directamente en este código
            file_url = attachment.url

            # Guardamos el archivo en nuestro computador o servidor (donde corre el bot)
            # El archivo se guardará en la misma carpeta donde está nuestro código
            await attachment.save(f"./{attachment.filename}")

            # Usamos la función de inteligencia artificial llamada get_class para predecir qué hay en la imagen
            # Esta función ya debe estar creada y cargará el modelo (keras_model.h5) y las etiquetas (labels.txt)
            resultado = get_class(
                model_path="keras_model.h5",       # Archivo del modelo entrenado
                labels_path="labels.txt",          # Lista con los nombres de las clases (por ejemplo, perro, gato, árbol)
                image_path=file_name               # Imagen que el usuario subió y que ya guardamos
            )

            # Enviamos el resultado de la predicción al canal de Discord
            # Por ejemplo: "Perro - 95% de seguridad"
            await ctx.send(resultado)

    else:
        # Si el usuario no subió ninguna imagen, le mostramos este mensaje
        await ctx.send("Olvidaste subir la imagen:(")  # Mensaje en inglés: "Olvidaste subir la imagen"

token = "MTM1Mjc0NjYxODYxMjYxMzE3MQ.GouBlU.-bnhjxj6gnZ_TN8fiekM6rvf0Pmgy3iGfcBiD8   "
bot.run(token)
