/// Domain contract for authentication (implemented in the data layer).
abstract class AuthRepository {
  /// Authenticate and return an access token.
  Future<String> login({required String email, required String password});
}
