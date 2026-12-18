from .constants import _get_const


# ref: [NSAttributedStringKey | Apple Developer Documentation](https://developer.apple.com/documentation/foundation/nsattributedstringkey?language=objc)
class NSAttributedStringKey:
  backgroundColor: str = str(_get_const('NSBackgroundColorAttributeName'))
  baselineOffset: str = str(_get_const('NSBaselineOffsetAttributeName'))
  font: str = str(_get_const('NSFontAttributeName'))
  foregroundColor: str = str(_get_const('NSForegroundColorAttributeName'))
  glyphInfo: str = str(_get_const('NSGlyphInfoAttributeName'))
  kern: str = str(_get_const('NSKernAttributeName'))
  ligature: str = str(_get_const('NSLigatureAttributeName'))
  paragraphStyle: str = str(_get_const('NSParagraphStyleAttributeName'))
  strikethroughColor: str = str(
    _get_const('NSStrikethroughColorAttributeName'))
  strikethroughStyle: str = str(
    _get_const('NSStrikethroughStyleAttributeName'))
  strokeColor: str = str(_get_const('NSStrokeColorAttributeName'))
  strokeWidth: str = str(_get_const('NSStrokeWidthAttributeName'))
  superscript: str = str(_get_const('NSSuperscriptAttributeName'))
  tracking: str = str(_get_const('NSTrackingAttributeName'))
  underlineColor: str = str(_get_const('NSUnderlineColorAttributeName'))
  underlineStyle: str = str(_get_const('NSUnderlineStyleAttributeName'))
  writingDirection: str = str(_get_const('NSWritingDirectionAttributeName'))
  cursor: str = str(_get_const('NSCursorAttributeName'))
  link: str = str(_get_const('NSLinkAttributeName'))
  markedClauseSegment: str = str(
    _get_const('NSMarkedClauseSegmentAttributeName'))
  replacementIndex: str = str(_get_const('NSReplacementIndexAttributeName'))
  shadow: str = str(_get_const('NSShadowAttributeName'))
  spellingState: str = str(_get_const('NSSpellingStateAttributeName'))
  # suggestionHighlight: str = str(_get_const('CSSuggestionHighlightAttributeName'))
  textAlternatives: str = str(_get_const('NSTextAlternativesAttributeName'))
  textEffect: str = str(_get_const('NSTextEffectAttributeName'))
  # textHighlightColorScheme: str = str(_get_const('NSTextHighlightColorSchemeAttributeName'))
  # textHighlightStyle: str = str(_get_const('NSTextHighlightStyleAttributeName'))
  textItemTag: str = str(_get_const('UITextItemTagAttributeName'))
  toolTip: str = str(_get_const('NSToolTipAttributeName'))
  # adaptiveImageGlyph: str = str(_get_const('NSAdaptiveImageGlyphAttributeName'))
  attachment: str = str(_get_const('NSAttachmentAttributeName'))
  # accessibilityAlignment: str = str(_get_const('NSAccessibilityTextAlignmentAttribute'))
  # accessibilityAnnotationTextAttribute: str = str(_get_const('NSAccessibilityAnnotationTextAttribute'))
  # accessibilityAttachment: str = str(_get_const('NSAccessibilityAttachmentTextAttribute'))
  # accessibilityAutocorrected: str = str(_get_const('NSAccessibilityAutocorrectedTextAttribute'))
  # accessibilityBackgroundColor: str = str(_get_const('NSAccessibilityBackgroundColorTextAttribute'))
  # accessibilityCustomText: str = str(_get_const('NSAccessibilityCustomTextAttribute'))
  # accessibilityFont: str = str(_get_const('NSAccessibilityFontTextAttribute'))
  # accessibilityForegroundColor: str = str(_get_const('NSAccessibilityForegroundColorTextAttribute'))
  # accessibilityLanguage: str = str(_get_const('NSAccessibilityLanguageTextAttribute'))
  # accessibilityLink: str = str(_get_const('NSAccessibilityLinkTextAttribute'))
  # accessibilityListItemIndex: str = str(_get_const('NSAccessibilityListItemIndexTextAttribute'))
  # accessibilityListItemLevel: str = str(_get_const('NSAccessibilityListItemLevelTextAttribute'))
  # accessibilityListItemPrefix: str = str(_get_const('NSAccessibilityListItemPrefixTextAttribute'))
  # accessibilityMarkedMisspelled: str = str(_get_const('NSAccessibilityMarkedMisspelledTextAttribute'))
  # accessibilityMisspelled: str = str(_get_const('NSAccessibilityMisspelledTextAttribute'))
  # accessibilityShadow: str = str(_get_const('NSAccessibilityShadowTextAttribute'))
  accessibilitySpeechAnnouncementPriority: str = str(
    _get_const('UIAccessibilitySpeechAttributeAnnouncementPriority'))
  accessibilitySpeechIPANotation: str = str(
    _get_const('UIAccessibilitySpeechAttributeIPANotation'))
  accessibilitySpeechLanguage: str = str(
    _get_const('UIAccessibilitySpeechAttributeLanguage'))
  accessibilitySpeechPitch: str = str(
    _get_const('UIAccessibilitySpeechAttributePitch'))
  accessibilitySpeechPunctuation: str = str(
    _get_const('UIAccessibilitySpeechAttributePunctuation'))
  accessibilitySpeechQueueAnnouncement: str = str(
    _get_const('UIAccessibilitySpeechAttributeQueueAnnouncement'))
  accessibilitySpeechSpellOut: str = str(
    _get_const('UIAccessibilitySpeechAttributeSpellOut'))
  accessibilityTextCustom: str = str(
    _get_const('UIAccessibilityTextAttributeCustom'))
  accessibilityTextHeadingLevel: str = str(
    _get_const('UIAccessibilityTextAttributeHeadingLevel'))
  # accessibilityStrikethrough: str = str(_get_const('NSAccessibilityStrikethroughTextAttribute'))
  # accessibilityStrikethroughColor: str = str(_get_const('NSAccessibilityStrikethroughColorTextAttribute'))
  # accessibilitySuperscript: str = str(_get_const('NSAccessibilitySuperscriptTextAttribute'))
  # accessibilityUnderline: str = str(_get_const('NSAccessibilityUnderlineTextAttribute'))
  # accessibilityUnderlineColor: str = str(_get_const('NSAccessibilityUnderlineColorTextAttribute'))
  UIAccessibilityTextAttributeContext: str = str(
    _get_const('UIAccessibilityTextAttributeContext'))
  inlinePresentationIntent: str = str(
    _get_const('NSInlinePresentationIntentAttributeName'))
  presentationIntentAttributeName: str = str(
    _get_const('NSPresentationIntentAttributeName'))
  markdownSourcePosition: str = str(
    _get_const('NSMarkdownSourcePositionAttributeName'))
  alternateDescription: str = str(
    _get_const('NSAlternateDescriptionAttributeName'))
  imageURL: str = str(_get_const('NSImageURLAttributeName'))
  languageIdentifier: str = str(
    _get_const('NSLanguageIdentifierAttributeName'))
  morphology: str = str(_get_const('NSMorphologyAttributeName'))
  inflectionRule: str = str(_get_const('NSInflectionRuleAttributeName'))
  inflectionAlternative: str = str(
    _get_const('NSInflectionAlternativeAttributeName'))
  agreeWithArgument: str = str(
    _get_const('NSInflectionAgreementArgumentAttributeName'))
  agreeWithConcept: str = str(
    _get_const('NSInflectionAgreementConceptAttributeName'))
  referentConcept: str = str(
    _get_const('NSInflectionReferentConceptAttributeName'))
  # localizedNumberFormat: str = str(_get_const('NSLocalizedNumberFormatAttributeName'))
  expansion: str = str(_get_const('NSExpansionAttributeName'))
  obliqueness: str = str(_get_const('NSObliquenessAttributeName'))
  verticalGlyphForm: str = str(_get_const('NSVerticalGlyphFormAttributeName'))
  characterShapeAttributeName: str = str(
    _get_const('NSCharacterShapeAttributeName'))
  # usesScreenFontsDocumentAttribute: str = str(_get_const('NSUsesScreenFontsDocumentAttribute'))

