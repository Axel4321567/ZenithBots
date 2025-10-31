/**
 * Formatea tiempo en formato legible
 */
function formatTime(seconds) {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    const secs = Math.floor(seconds % 60);

    if (hours > 0) {
        return `${hours}:${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }
    return `${minutes}:${secs.toString().padStart(2, '0')}`;
}

/**
 * Formatea bytes en formato legible
 */
function formatBytes(bytes, decimals = 2) {
    if (bytes === 0) return '0 Bytes';

    const k = 1024;
    const dm = decimals < 0 ? 0 : decimals;
    const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB', 'PB', 'EB', 'ZB', 'YB'];

    const i = Math.floor(Math.log(bytes) / Math.log(k));

    return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
}

/**
 * Capitaliza la primera letra de una cadena
 */
function capitalize(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
}

/**
 * Trunca texto si es muy largo
 */
function truncateText(text, maxLength = 100) {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength - 3) + '...';
}

/**
 * Valida si una URL es válida
 */
function isValidUrl(string) {
    try {
        new URL(string);
        return true;
    } catch (_) {
        return false;
    }
}

/**
 * Genera un ID único simple
 */
function generateId() {
    return Math.random().toString(36).substr(2, 9);
}

/**
 * Pausa la ejecución por un tiempo determinado
 */
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Obtiene un elemento aleatorio de un array
 */
function getRandomElement(array) {
    return array[Math.floor(Math.random() * array.length)];
}

/**
 * Verifica si un usuario es desarrollador
 */
function isDeveloper(userId) {
    const developerIds = process.env.DEVELOPER_IDS?.split(',') || [];
    return developerIds.includes(userId);
}

/**
 * Formatea un número con separadores de miles
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * Obtiene la diferencia de tiempo entre dos fechas en formato legible
 */
function getTimeDifference(date1, date2 = new Date()) {
    const diffTime = Math.abs(date2 - date1);
    const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24));
    const diffHours = Math.floor((diffTime % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const diffMinutes = Math.floor((diffTime % (1000 * 60 * 60)) / (1000 * 60));

    if (diffDays > 0) return `${diffDays} día${diffDays > 1 ? 's' : ''}`;
    if (diffHours > 0) return `${diffHours} hora${diffHours > 1 ? 's' : ''}`;
    return `${diffMinutes} minuto${diffMinutes > 1 ? 's' : ''}`;
}

module.exports = {
    formatTime,
    formatBytes,
    capitalize,
    truncateText,
    isValidUrl,
    generateId,
    sleep,
    getRandomElement,
    isDeveloper,
    formatNumber,
    getTimeDifference
};