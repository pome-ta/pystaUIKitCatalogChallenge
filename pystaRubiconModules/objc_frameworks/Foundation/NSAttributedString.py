from .constants import _get_const


# ref: [NSAttributedStringKey | Apple Developer Documentation](https://developer.apple.com/documentation/foundation/nsattributedstringkey?language=objc)
class NSAttributedStringKey:
  backgroundColor: str = _get_const('NSBackgroundColorAttributeName')
  baselineOffset: str = _get_const('NSBaselineOffsetAttributeName')
  font: str = _get_const('NSFontAttributeName')
  foregroundColor: str = _get_const('NSForegroundColorAttributeName')
  glyphInfo: str = _get_const('NSGlyphInfoAttributeName')
  kern: str = _get_const('NSKernAttributeName')
  ligature: str = _get_const('NSLigatureAttributeName')
  paragraphStyle: str = _get_const('NSParagraphStyleAttributeName')
  strikethroughColor: str = _get_const('NSStrikethroughColorAttributeName')
  strikethroughStyle: str = _get_const('NSStrikethroughStyleAttributeName')
  strokeColor: str = _get_const('NSStrokeColorAttributeName')
  strokeWidth: str = _get_const('NSStrokeWidthAttributeName')
  superscript: str = _get_const('NSSuperscriptAttributeName')
  tracking: str = _get_const('NSTrackingAttributeName')
  underlineColor: str = _get_const('NSUnderlineColorAttributeName')
  underlineStyle: str = _get_const('NSUnderlineStyleAttributeName')
  writingDirection: str = _get_const('NSWritingDirectionAttributeName')
  cursor: str = _get_const('NSCursorAttributeName')
  link: str = _get_const('NSLinkAttributeName')
  markedClauseSegment: str = _get_const('NSMarkedClauseSegmentAttributeName')
  replacementIndex: str = _get_const('NSReplacementIndexAttributeName')
  shadow: str = _get_const('NSShadowAttributeName')
  spellingState: str = _get_const('NSSpellingStateAttributeName')
  # suggestionHighlight: str = _get_const('CSSuggestionHighlightAttributeName')
  textAlternatives: str = _get_const('NSTextAlternativesAttributeName')
  textEffect: str = _get_const('NSTextEffectAttributeName')
  # textHighlightColorScheme: str = _get_const('NSTextHighlightColorSchemeAttributeName')
  # textHighlightStyle: str = _get_const('NSTextHighlightStyleAttributeName')
  textItemTag: str = _get_const('UITextItemTagAttributeName')
  toolTip: str = _get_const('NSToolTipAttributeName')
  # adaptiveImageGlyph: str = _get_const('NSAdaptiveImageGlyphAttributeName')
  attachment: str = _get_const('NSAttachmentAttributeName')
  # accessibilityAlignment: str = _get_const('NSAccessibilityTextAlignmentAttribute')
  # accessibilityAnnotationTextAttribute: str = _get_const('NSAccessibilityAnnotationTextAttribute')
  # accessibilityAttachment: str = _get_const('NSAccessibilityAttachmentTextAttribute')
  # accessibilityAutocorrected: str = _get_const('NSAccessibilityAutocorrectedTextAttribute')
  # accessibilityBackgroundColor: str = _get_const('NSAccessibilityBackgroundColorTextAttribute')
  # accessibilityCustomText: str = _get_const('NSAccessibilityCustomTextAttribute')
  # accessibilityFont: str = _get_const('NSAccessibilityFontTextAttribute')
  # accessibilityForegroundColor: str = _get_const('NSAccessibilityForegroundColorTextAttribute')
  # accessibilityLanguage: str = _get_const('NSAccessibilityLanguageTextAttribute')
  # accessibilityLink: str = _get_const('NSAccessibilityLinkTextAttribute')
  # accessibilityListItemIndex: str = _get_const('NSAccessibilityListItemIndexTextAttribute')
  # accessibilityListItemLevel: str = _get_const('NSAccessibilityListItemLevelTextAttribute')
  # accessibilityListItemPrefix: str = _get_const('NSAccessibilityListItemPrefixTextAttribute')
  # accessibilityMarkedMisspelled: str = _get_const('NSAccessibilityMarkedMisspelledTextAttribute')
  # accessibilityMisspelled: str = _get_const('NSAccessibilityMisspelledTextAttribute')
  # accessibilityShadow: str = _get_const('NSAccessibilityShadowTextAttribute')
  accessibilitySpeechAnnouncementPriority: str = _get_const(
    'UIAccessibilitySpeechAttributeAnnouncementPriority')
  accessibilitySpeechIPANotation: str = _get_const(
    'UIAccessibilitySpeechAttributeIPANotation')
  accessibilitySpeechLanguage: str = _get_const(
    'UIAccessibilitySpeechAttributeLanguage')
  accessibilitySpeechPitch: str = _get_const(
    'UIAccessibilitySpeechAttributePitch')
  accessibilitySpeechPunctuation: str = _get_const(
    'UIAccessibilitySpeechAttributePunctuation')
  accessibilitySpeechQueueAnnouncement: str = _get_const(
    'UIAccessibilitySpeechAttributeQueueAnnouncement')
  accessibilitySpeechSpellOut: str = _get_const(
    'UIAccessibilitySpeechAttributeSpellOut')
  accessibilityTextCustom: str = _get_const(
    'UIAccessibilityTextAttributeCustom')
  accessibilityTextHeadingLevel: str = _get_const(
    'UIAccessibilityTextAttributeHeadingLevel')
  # accessibilityStrikethrough: str = _get_const('NSAccessibilityStrikethroughTextAttribute')
  # accessibilityStrikethroughColor: str = _get_const('NSAccessibilityStrikethroughColorTextAttribute')
  # accessibilitySuperscript: str = _get_const('NSAccessibilitySuperscriptTextAttribute')
  # accessibilityUnderline: str = _get_const('NSAccessibilityUnderlineTextAttribute')
  # accessibilityUnderlineColor: str = _get_const('NSAccessibilityUnderlineColorTextAttribute')
  UIAccessibilityTextAttributeContext: str = _get_const(
    'UIAccessibilityTextAttributeContext')
  inlinePresentationIntent: str = _get_const(
    'NSInlinePresentationIntentAttributeName')
  presentationIntentAttributeName: str = _get_const(
    'NSPresentationIntentAttributeName')
  markdownSourcePosition: str = _get_const(
    'NSMarkdownSourcePositionAttributeName')
  alternateDescription: str = _get_const('NSAlternateDescriptionAttributeName')
  imageURL: str = _get_const('NSImageURLAttributeName')
  languageIdentifier: str = _get_const('NSLanguageIdentifierAttributeName')
  morphology: str = _get_const('NSMorphologyAttributeName')
  inflectionRule: str = _get_const('NSInflectionRuleAttributeName')
  inflectionAlternative: str = _get_const(
    'NSInflectionAlternativeAttributeName')
  agreeWithArgument: str = _get_const(
    'NSInflectionAgreementArgumentAttributeName')
  agreeWithConcept: str = _get_const(
    'NSInflectionAgreementConceptAttributeName')
  referentConcept: str = _get_const('NSInflectionReferentConceptAttributeName')
  # localizedNumberFormat: str = _get_const('NSLocalizedNumberFormatAttributeName')
  expansion: str = _get_const('NSExpansionAttributeName')
  obliqueness: str = _get_const('NSObliquenessAttributeName')
  verticalGlyphForm: str = _get_const('NSVerticalGlyphFormAttributeName')
  characterShapeAttributeName: str = _get_const(
    'NSCharacterShapeAttributeName')
  # usesScreenFontsDocumentAttribute: str = _get_const('NSUsesScreenFontsDocumentAttribute')

