# My Box — Mobile (Flutter)

Employee mobile app built with **Clean Architecture + MVVM**, Riverpod for
dependency injection/state, and GoRouter for navigation. Material 3 with
light & dark themes.

## Structure

```
lib/
├── core/
│   ├── theme/     # Material 3 light/dark themes (corporate blue seed)
│   ├── router/    # GoRouter configuration (Riverpod provider)
│   └── network/   # Dio client provider
└── features/
    ├── auth/
    │   ├── domain/        # AuthRepository (contract)
    │   ├── data/          # AuthRepositoryImpl (Dio)
    │   └── presentation/  # AuthController (view-model) + LoginPage
    ├── messages/          # (scaffold for message submission)
    └── home/presentation/ # Splash, Onboarding, Home
```

## Run

```bash
flutter pub get
# Android emulator reaches host API via 10.0.2.2
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8000/api/v1
```

## Quality

```bash
flutter analyze
flutter test
```

> Note: platform folders (`android/`, `ios/`) are generated with
> `flutter create .` on first checkout (kept out of the skeleton to avoid
> committing large generated toolchain files).
