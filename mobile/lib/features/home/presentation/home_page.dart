import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../auth/presentation/auth_controller.dart';

/// Authenticated home with quick actions to submit new messages.
class HomePage extends ConsumerWidget {
  const HomePage({super.key});

  static const _actions = [
    ('Réclamation', Icons.report_gmailerrorred_outlined),
    ('Suggestion', Icons.lightbulb_outline),
    ('Compliment', Icons.favorite_outline),
    ('Alerte', Icons.warning_amber_outlined),
    ('Idée', Icons.tips_and_updates_outlined),
    ('Incident', Icons.bolt_outlined),
  ];

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Accueil'),
        actions: [
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: () {
              ref.read(authControllerProvider.notifier).logout();
              context.go('/login');
            },
          ),
        ],
      ),
      body: GridView.count(
        crossAxisCount: 2,
        padding: const EdgeInsets.all(16),
        mainAxisSpacing: 16,
        crossAxisSpacing: 16,
        children: [
          for (final (label, icon) in _actions)
            Card(
              child: InkWell(
                borderRadius: BorderRadius.circular(16),
                onTap: () {},
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Icon(icon, size: 40),
                    const SizedBox(height: 12),
                    Text(label),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }
}
