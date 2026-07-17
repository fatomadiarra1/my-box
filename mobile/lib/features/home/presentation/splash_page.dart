import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

/// Branded splash screen shown at startup.
class SplashPage extends StatefulWidget {
  const SplashPage({super.key});

  @override
  State<SplashPage> createState() => _SplashPageState();
}

class _SplashPageState extends State<SplashPage> {
  @override
  void initState() {
    super.initState();
    Future.delayed(const Duration(milliseconds: 1200), () {
      if (mounted) context.go('/onboarding');
    });
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(Icons.all_inbox_rounded, size: 72, color: scheme.primary),
            const SizedBox(height: 16),
            Text('My Box', style: Theme.of(context).textTheme.headlineMedium),
          ],
        ),
      ),
    );
  }
}
