import sys
from src.interface_adapters.repositories.in_memory_anime_repository import InMemoryAnimeRepository
from src.interface_adapters.repositories.in_memory_user_repository import InMemoryUserRepository
from src.interface_adapters.repositories.in_memory_collection_repository import InMemoryCollectionRepository
from src.interface_adapters.controllers.anime_controller import AnimeController
from src.interface_adapters.controllers.user_controller import UserController
from src.interface_adapters.controllers.collection_controller import CollectionController

# Bug fix #1/#2: each controller gets its own correct repository, not the whole tuple
anime_repository = InMemoryAnimeRepository()
user_repository = InMemoryUserRepository()
collection_repository = InMemoryCollectionRepository()

controller = AnimeController(anime_repository)
user_controller = UserController(user_repository)
# Bug fix #2: CollectionController needs 3 repos, pass them all
collection_controller = CollectionController(collection_repository, user_repository, anime_repository)

def run_cli():
    print("==========================================================================\n YOKOSO !! to Anime Collection Manager\n==========================================================================")
    
    while True:
        print("\nAllow me to display our services, My Lord :\n1: Add an anime\n2: List all animes\n3: Update episodes\n4: Rate anime\n5: Delete anime\n6: Create User\n7: Create Collection\n8: Add Anime to Collection\n9: List Collections\n10: Delete Collection\n11: Remove anime from collection\n12: Exit")
        choice = input("Which number is in your liking ? : ")

        if choice == "1":
            title = input("Anime title: ")
            total = input("Total number of episodes (leave blank if unknown): ")
            total = int(total) if total.isdigit() else None
            data = {"title": title, "total_episodes": total}
            try:
                res = controller.add_anime(data)
                print(f"✅ Anime added with ID: {res.id}")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "2":
            animes = controller.list_animes()
            if not animes:
                print("No anime in your collection yet, My Lord.")
            for a in animes:
                rating_str = f"{a.rating}/10" if a.rating is not None else "Not Rated"
                total_ep_str = a.total_episodes if a.total_episodes is not None else "Unknown"
                print(f"- {a.title} (ID: {a.id}) | Status: {a.status} | Watched: {a.watched_episodes}/{total_ep_str} | Rating: {rating_str}")

        elif choice == "3":

           
            title = input("Anime Title: ")
            count = int(input("Episodes watched: "))
            try:
                
                controller.update_watch_status_by_title(title, count) 
                print("✅ Status updated!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "4":
           
            anime_title = input("Anime title: ")
            rating = input("What rating would you give, My Lord? (1-10): ")
            try:
                rating_val = float(rating)
                controller.rate_anime(anime_title, rating_val)
                print("✅ Rating updated, My Lord!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "5":
           
            anime_id = input("Anime title: ")
            try:
                controller.delete_anime(anime_id)
                print("✅ Anime has been successfully banished, My Lord!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "6":
            username = input("Username: ")
            email = input("Email (optional, press Enter to skip): ").strip()
            password = input("Password: ").strip()
    
            try:
                user_controller.create_user({"username": username, "email": email if email else None, "password": password})
                print("✅ User registered!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "7":
            username = input("Your username: ")
            password = input("Your password: ")
            name = input("Collection name: ")
            try:
                collection =  collection_controller.create_collection(username, name, password)
                print("✅ Collection created!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "8":
            collection_name = input("Collection name: ")
            password = input("Your password: ")
            anime_title = input("Anime title: ")
           
            try:
                collection_controller.add_anime_to_collection(collection_name, anime_title, password)
                print("✅ Anime added to collection!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "9":
            username = input("Your username: ")
            password = input("Your password: ")
            try:
                collections = collection_controller.list_user_collections(username, password)
                if not collections:
                    print("No collections found for this user, Sir")
                for c in collections:
                    print(f"- {c.name} (ID: {c.id}) | Anime count: {len(c.anime_ids)}")
            except Exception as e:
                print(f"❌ Error: {e}")
           
          
        elif choice == "11": 
            collection_name = input("Collection name: ")
            password = input("Your password: ")
            anime_id = input("Which anime should i remove ?: ")
            try:
                collection_controller.remove_anime_from_collection(collection_name, anime_id, password)
                print("✅ Anime removed successfully!")
            except Exception as e:
                print(f"❌ Error: {e}")

        elif choice == "10":
            collection_name = input("Can you give the name of the collection ?: ")
            password = input("Your password: ")
            try:
                collection_controller.delete_collection(collection_name, password)
                print("✅ Collection deleted successfully!")
            except Exception as e:
                print(f"❌ Error: {e}")


        elif choice == "12":
            print("Goodbye, My Lord!")
            sys.exit()
        
        else:
            print("Invalid choice.")