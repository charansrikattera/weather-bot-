import logging
import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackContext

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Replace with your actual bot token and OpenWeatherMap API key
BOT_TOKEN = '7168069234:AAHfpZgl-uU0zwlp_ewPqQuNE388J2IvHC8'
WEATHER_API_KEY = '9b379747054d3751f7c278093bcbcc7b'

# Command handler for the /start command
async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Hi! I am your Weather Bot. Send me a city name to get the current weather information.')

# Command handler for the /help command
async def help_command(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Send me a city name to get the current weather information.')

# Message handler to process user messages and fetch weather information
async def handle_message(update: Update, context: CallbackContext) -> None:
    city_name = update.message.text
    weather_info = get_weather(city_name)
    await update.message.reply_text(weather_info)

# Function to fetch weather information from OpenWeatherMap API
def get_weather(city_name: str) -> str:
    api_url = f'http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={WEATHER_API_KEY}&units=metric'
    response = requests.get(api_url)

    if response.status_code == 200:
        data = response.json()
        city = data['name']
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        return f'Weather in {city}:\nTemperature: {temp}°C\nDescription: {description}'
    else:
        return 'Sorry, I could not retrieve the weather information. Please check the city name and try again.'

# Main function to set up and start the bot
def main() -> None:
    # Create the application and pass it your bot token
    application = Application.builder().token(BOT_TOKEN).build()

    # Register the handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Start the Bot
    application.run_polling()

if __name__ == '__main__':
    main()
