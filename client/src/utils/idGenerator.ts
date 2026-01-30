// Utility for generating unique IDs
// This isolates impure Date.now() or random calls from components

export const generateId = (prefix: string = ''): string => {
  return `${prefix}${Date.now()}`;
};

export const generateEnrollmentId = (): string => {
  return generateId('ENR-');
};

export const generateImportId = (index: number): string => {
  return `IMP-${Date.now()}-${index}`;
};
