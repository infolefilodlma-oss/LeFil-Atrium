import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:humhub/util/notifications/service.dart';

void main() {
  group('NotificationService.redirectUrlFromPayload', () {
    test('returns a non-empty destination', () {
      final payload = jsonEncode({'redirectUrl': 'https://atrium.example/content/42'});

      expect(
        NotificationService.redirectUrlFromPayload(payload),
        'https://atrium.example/content/42',
      );
    });

    test('returns null for absent, empty, and malformed destinations', () {
      expect(NotificationService.redirectUrlFromPayload(null), isNull);
      expect(NotificationService.redirectUrlFromPayload(''), isNull);
      expect(NotificationService.redirectUrlFromPayload(jsonEncode({'redirectUrl': ''})), isNull);
      expect(NotificationService.redirectUrlFromPayload('{invalid'), isNull);
    });
  });
}
