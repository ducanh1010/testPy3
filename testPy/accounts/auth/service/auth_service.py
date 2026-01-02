from accounts.auth.repositories.auth_repository import AuthRepository


class AuthService:

    @staticmethod
    def login(username, password):
        user = AuthRepository.authenticate(username, password)
        if not user:
            return None
        # token = AuthRepository.get_or_create_token(user)
        return{
        # "access_token": token,
        "token_type": "Token",
        }
