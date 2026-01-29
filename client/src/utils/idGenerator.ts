/**
 * Generates a unique ID based on the current timestamp.
 * This function isolates the impure Date.now() call.
 */
export const generateEnrollmentId = (): number => {
    return Date.now();
};
