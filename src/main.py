from ingest import parser
from analysis import entity_extractor
from stories import story_builder
from visualization import email_barchart
from visualization import topic_barchart
from visualization import sender_pie, email_timeline, entity_frequency
from visualization import email_sentiment_heatmap
from visualization import animated_sentiment_trend
from visualization import wordcloud_by_sender, keyword_trend








def main():
    print("=== Enron Email Analyzer ===")
    print("1. Parse Emails")
    print("2. Extract Entities")
    print("3. Visualize Network")
    print("4. Generate Story")
    print("5. topic barchart")
    print("6. Pie Chart of Top Senders")
    print("7. Line Chart of Email Activity Over Time")
    print("8. Bar Chart of Top Entities (People/Orgs)")
    print("9. Sentiment Heatmap (Emotional Tone by Day)")
    print("10. Animated Sentiment Trend (Saved as GIF)")
    print("11. Word Cloud by Sender")
    print("12. Keyword Trend Over Time")


    
    choice = input("Choose action [1-4]: ")

    if choice == "1":
        df = parser.process_emails("data/raw/")
        df.to_csv("data/cleaned/emails.csv", index=False)
    elif choice == "2":
        entity_extractor.tag_entities("data/cleaned/emails.csv", "data/cleaned/emails_tagged.csv")
    elif choice == "3":
        email_barchart.draw_sender_frequency("data/cleaned/emails_tagged.csv")
    elif choice == "4":
        keyword = input("Enter a keyword: ")
        story_builder.find_storylines("data/cleaned/emails_tagged.csv", keyword)
    elif choice == "5":
        topic_barchart.draw_topic_barchart("data/cleaned/emails_tagged.csv")
    elif choice == "6":
        sender_pie.draw_sender_pie("data/cleaned/emails_tagged.csv")
    elif choice == "7":
        email_timeline.draw_email_timeline("data/cleaned/emails_tagged.csv")
    elif choice == "8":
        entity_frequency.draw_entity_frequency("data/cleaned/emails_tagged.csv")
    elif choice == "9":
        email_sentiment_heatmap.draw_sentiment_heatmap("data/cleaned/emails_tagged.csv")
    elif choice == "10":
        animated_sentiment_trend.animate_sentiment_trend("data/cleaned/emails_tagged.csv", output_format='gif')
    elif choice == "11":
        wordcloud_by_sender.draw_wordcloud_by_sender("data/cleaned/emails_tagged.csv")
    elif choice == "12":
        keyword_trend.draw_keyword_trend("data/cleaned/emails_tagged.csv")
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
