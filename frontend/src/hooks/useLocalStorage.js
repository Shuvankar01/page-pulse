import { useState, useEffect } from "react";

/**
 * Syncs a React state value with localStorage.
 * Handles JSON serialization and parse errors gracefully.
 */
export function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch {
      return initialValue;
    }
  });

  useEffect(() => {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch {
      // Ignore write errors (e.g. private browsing storage quota)
    }
  }, [key, value]);

  const remove = () => {
    setValue(initialValue);
    window.localStorage.removeItem(key);
  };

  return [value, setValue, remove];
}
