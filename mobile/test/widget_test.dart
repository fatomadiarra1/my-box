import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:my_box/features/home/presentation/onboarding_page.dart';

void main() {
  testWidgets('Onboarding shows the first slide and CTA', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: OnboardingPage()));

    expect(find.text('Exprimez-vous'), findsOneWidget);
    expect(find.text('Commencer'), findsOneWidget);
  });
}
