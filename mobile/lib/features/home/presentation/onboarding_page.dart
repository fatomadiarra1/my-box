import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

/// Simple 3-step onboarding carousel.
class OnboardingPage extends StatelessWidget {
  const OnboardingPage({super.key});

  static const _slides = [
    ('Exprimez-vous', 'Réclamations, idées, alertes — en toute simplicité.'),
    ('Confidentialité', 'Mode anonyme et chiffrement de bout en bout.'),
    ('Impact', "L'IA analyse et améliore le climat social."),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            Expanded(
              child: PageView.builder(
                itemCount: _slides.length,
                itemBuilder: (context, i) {
                  final (title, subtitle) = _slides[i];
                  return Padding(
                    padding: const EdgeInsets.all(32),
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text(title,
                            style: Theme.of(context).textTheme.headlineMedium),
                        const SizedBox(height: 12),
                        Text(subtitle, textAlign: TextAlign.center),
                      ],
                    ),
                  );
                },
              ),
            ),
            Padding(
              padding: const EdgeInsets.all(24),
              child: FilledButton(
                onPressed: () => context.go('/login'),
                child: const Text('Commencer'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
