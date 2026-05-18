export const storageKeys = {
  TOKEN: "access_token",
  REFRESH_TOKEN: "refresh_token",
  USER: "user_data",
  THEME: "theme_preference",
};

export const storage = {
  getToken: () => localStorage.getItem(storageKeys.TOKEN),
  setToken: (token: string) => localStorage.setItem(storageKeys.TOKEN, token),
  removeToken: () => localStorage.removeItem(storageKeys.TOKEN),
  getUser: () => {
    const user = localStorage.getItem(storageKeys.USER);
    return user ? JSON.parse(user) : null;
  },
  setUser: (user: any) => localStorage.setItem(storageKeys.USER, JSON.stringify(user)),
};
