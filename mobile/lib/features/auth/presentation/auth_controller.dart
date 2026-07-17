import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../data/auth_repository_impl.dart';

/// Authentication session state (MVVM view-model).
class AuthState {
  const AuthState({this.token, this.loading = false, this.error});

  final String? token;
  final bool loading;
  final String? error;

  bool get isAuthenticated => token != null;

  AuthState copyWith({String? token, bool? loading, String? error}) => AuthState(
        token: token ?? this.token,
        loading: loading ?? this.loading,
        error: error,
      );
}

class AuthController extends StateNotifier<AuthState> {
  AuthController(this._ref) : super(const AuthState());

  final Ref _ref;

  Future<void> login(String email, String password) async {
    state = state.copyWith(loading: true, error: null);
    try {
      final token = await _ref.read(authRepositoryProvider).login(
            email: email,
            password: password,
          );
      state = state.copyWith(token: token, loading: false);
    } catch (_) {
      state = state.copyWith(loading: false, error: 'Identifiants invalides');
    }
  }

  void logout() => state = const AuthState();
}

final authControllerProvider =
    StateNotifierProvider<AuthController, AuthState>((ref) => AuthController(ref));
