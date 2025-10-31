const fs = require('fs');
const path = require('path');
const { Collection } = require('discord.js');
const { logger } = require('./logger');

/**
 * Carga todos los comandos desde un directorio
 */
async function loadCommands(client, commandsPath) {
    if (!fs.existsSync(commandsPath)) {
        logger.warn(`Directorio de comandos no encontrado: ${commandsPath}`);
        return;
    }

    client.commands = client.commands || new Collection();
    
    const commandFiles = fs.readdirSync(commandsPath).filter(file => file.endsWith('.js'));

    for (const file of commandFiles) {
        const filePath = path.join(commandsPath, file);
        try {
            delete require.cache[require.resolve(filePath)];
            const command = require(filePath);

            if ('data' in command && 'execute' in command) {
                client.commands.set(command.data.name, command);
                logger.debug(`Comando cargado: ${command.data.name}`);
            } else {
                logger.warn(`El comando en ${filePath} no tiene las propiedades requeridas 'data' o 'execute'.`);
            }
        } catch (error) {
            logger.error(`Error cargando comando ${filePath}:`, error);
        }
    }
}

/**
 * Carga todos los eventos desde un directorio
 */
async function loadEvents(client, eventsPath) {
    if (!fs.existsSync(eventsPath)) {
        logger.warn(`Directorio de eventos no encontrado: ${eventsPath}`);
        return;
    }

    const eventFiles = fs.readdirSync(eventsPath).filter(file => file.endsWith('.js'));

    for (const file of eventFiles) {
        const filePath = path.join(eventsPath, file);
        try {
            delete require.cache[require.resolve(filePath)];
            const event = require(filePath);

            if (event.once) {
                client.once(event.name, (...args) => event.execute(...args));
            } else {
                client.on(event.name, (...args) => event.execute(...args));
            }
            
            logger.debug(`Evento cargado: ${event.name}`);
        } catch (error) {
            logger.error(`Error cargando evento ${filePath}:`, error);
        }
    }
}

/**
 * Recarga un comando específico
 */
function reloadCommand(client, commandName, commandsPath) {
    try {
        const commandPath = path.join(commandsPath, `${commandName}.js`);
        delete require.cache[require.resolve(commandPath)];
        
        const newCommand = require(commandPath);
        client.commands.set(newCommand.data.name, newCommand);
        
        logger.info(`Comando ${commandName} recargado exitosamente`);
        return true;
    } catch (error) {
        logger.error(`Error recargando comando ${commandName}:`, error);
        return false;
    }
}

module.exports = {
    loadCommands,
    loadEvents,
    reloadCommand
};