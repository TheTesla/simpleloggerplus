import io
import logging
import unittest
from importlib import metadata
from unittest import mock

import simpleloggerplus as package
from simpleloggerplus import simpleloggerplus as log
from simpleloggerplus.deepops import passwordFilter


class TestPasswordFilter(unittest.TestCase):

    def testSecretsAreHidden(self):
        for key in ['pass', 'passwd', 'password', 'passwort', 'sharedsecret', 'shared_secret']:
            with self.subTest(key):
                self.assertEqual({'user': 'me', key: '******'}, passwordFilter({'user': 'me', key: 'geheim'}))

    def testNestedStructuresAreFilteredAndNotChanged(self):
        config = {'domain': [{'passwd': 'geheim'}, {'a': {'pass': 'geheim'}}]}
        self.assertNotIn('geheim', str(passwordFilter(config)))
        self.assertEqual({'domain': [{'passwd': 'geheim'}, {'a': {'pass': 'geheim'}}]}, config)

    def testValuesWhichAreNoStringsDoNotFail(self):
        self.assertNotIn('1234', str(passwordFilter({'pass': None, 'passwd': 1234})))


class TestLog(unittest.TestCase):

    def capture(self, function, msg):
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        log.logger.addHandler(handler)
        self.addCleanup(log.logger.removeHandler, handler)
        with mock.patch.object(log.logger, 'level', logging.DEBUG):
            log.logger._cache.clear()
            function(msg)
        log.logger._cache.clear()
        return stream.getvalue()

    def testAllLevelsHideSecrets(self):
        for function in [log.debug, log.info, log.warn, log.error, log.critical]:
            with self.subTest(function.__name__):
                out = self.capture(function, {'user': 'me', 'pass': 'geheim'})
                self.assertIn('me', out)
                self.assertNotIn('geheim', out)

    def testDebugShowsTheLocation(self):
        self.assertIn('test_simpleloggerplus.py', self.capture(log.debug, 'text'))


class TestVersion(unittest.TestCase):

    def testVersionIsTheOneOfTheInstalledPackage(self):
        try:
            expected = metadata.version('simpleloggerplus')
        except metadata.PackageNotFoundError:
            expected = '0+unknown'
        self.assertEqual(expected, package.__version__)


if __name__ == '__main__':
    unittest.main()
