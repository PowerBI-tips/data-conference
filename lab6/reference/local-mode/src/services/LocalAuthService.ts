import type { AuthUser, IAuthService } from './IAuthService';

const KEY = 'ibcs-trainer:local-user';
const LOCAL_USER: AuthUser = { id: 'local-player', email: 'player@local', name: 'Local Player' };

/** Browser-only auth for offline play. No network calls. */
export class LocalAuthService implements IAuthService {
  readonly fabricAuthEnabled = false;

  async signIn(): Promise<AuthUser> {
    localStorage.setItem(KEY, JSON.stringify(LOCAL_USER));
    return LOCAL_USER;
  }

  async signOut(): Promise<void> {
    localStorage.removeItem(KEY);
  }

  async getCurrentUser(): Promise<AuthUser | null> {
    const raw = localStorage.getItem(KEY);
    return raw ? (JSON.parse(raw) as AuthUser) : null;
  }

  async initEmbeddedAuth(): Promise<AuthUser | null> {
    return null;
  }
}
