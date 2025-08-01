# # generate_questions_json.py

# import os
# import re
# import json

# TEX_DIR = "tex_extracted/2025_08_01_a0aba6599f5a23b77cb1g"
# TEX_FILE = os.path.join(TEX_DIR, "2025_08_01_a0aba6599f5a23b77cb1g.tex")
# IMAGE_DIR = os.path.join(TEX_DIR, "images")

# def extract_question_blocks(tex_text):
#     return tex_text.split(r"\section*{")[1:]  # first chunk is preamble

# def parse_question_block(block, qnum):
#     question_id = f"Math-{qnum}"

#     # Extract image references
#     image_paths = re.findall(r'\\includegraphics(?:\[.*?\])?{(.*?)}', block)
#     local_images = [os.path.join(IMAGE_DIR, img).replace("\\", "/") for img in image_paths]

#     # Remove graphics commands and preserve image notes
#     for i, img in enumerate(image_paths):
#         block = block.replace(f"\\includegraphics{{{img}}}", f"[image{i+1}: {local_images[i]}]")

#     # Extract answer (e.g., Ans. (a)) and solution
#     answer_match = re.search(r"Ans\.\s*\((\w)\)", block)
#     correct_option = answer_match.group(1).lower() if answer_match else None

#     # Split options
#     options = {}
#     for opt in ['a', 'b', 'c', 'd']:
#         pattern = rf"\(\s*{opt}\s*\)(.*?)(?=\(\s*[a-d]\s*\)|\\textbf{{Ans|$}})"
#         match = re.search(pattern, block, re.DOTALL)
#         if match:
#             options[opt] = {
#                 f"{opt}-option-text": match.group(1).strip(),
#                 f"{opt}-option-imageUrl": None,
#                 f"{opt}-option-imageDescription": None,
#                 f"{opt}-option-imageEmbedding": None
#             }

#     # Extract solution if available
#     sol_match = re.search(r"Sol\.\s*(.*)", block, re.DOTALL)
#     solution_text = sol_match.group(1).strip() if sol_match else None

#     return {
#         "QuestionID": question_id,
#         "subject": "Mathematics",
#         "difficultyLevel": "medium",
#         "question": {
#             "question-text": block.split("\\begin")[0].strip(),
#             "question-imageUrl": local_images[0] if local_images else None,
#             "question-imageDescription": None,
#             "question-imageEmbedding": None
#         },
#         "options": options,
#         "correctOption": correct_option,
#         "explanation": {
#             "explanation-text": solution_text,
#             "explanation-imageUrl": local_images[1] if len(local_images) > 1 else None,
#             "explanation-imageDescription": None,
#             "explanation-imageEmbedding": None
#         }
#     }

# def main():
#     with open(TEX_FILE, "r", encoding="utf-8") as f:
#         tex_text = f.read()

#     question_blocks = extract_question_blocks(tex_text)
#     all_questions = []

#     for i, block in enumerate(question_blocks):
#         question_data = parse_question_block(block, i + 1)
#         all_questions.append(question_data)

#     with open("final_questions.json", "w", encoding="utf-8") as f:
#         json.dump(all_questions, f, indent=2, ensure_ascii=False)

#     print(f"[✓] Saved {len(all_questions)} questions to final_questions.json")

# if __name__ == "__main__":
#     main()

# generate_questions_json.py (improved version)

#----------------------------------------------------------------------------------------------------

# import os
# import re
# import json

# TEX_DIR = "tex_extracted/2025_08_01_a0aba6599f5a23b77cb1g"
# TEX_FILE = os.path.join(TEX_DIR, "2025_08_01_a0aba6599f5a23b77cb1g.tex")
# IMAGE_DIR = os.path.join(TEX_DIR, "images")

# def extract_question_blocks(tex_text):
#     return re.split(r"\\section\*\{", tex_text)[1:]

# def parse_question_items_in_block(block, start_index):
#     questions = []
#     label_map = {'1': 'a', '2': 'b', '3': 'c', '4': 'd', 'A': 'a', 'B': 'b', 'C': 'c', 'D': 'd'}

#     if "\\item" not in block:
#         return questions

#     items = re.split(r"\\item", block)[1:]  # skip before the first item
#     for i, item in enumerate(items):
#         raw = item.strip()
#         if not raw:
#             continue

#         image_paths = re.findall(r'\\includegraphics(?:\[.*?\])?{(.*?)}', raw)
#         local_images = [os.path.join(IMAGE_DIR, img).replace("\\", "/") for img in image_paths]
#         for j, img in enumerate(image_paths):
#             raw = raw.replace(f"\\includegraphics{{{{{img}}}}}", f"[image{j+1}: {local_images[j]}]")

#         answer_match = re.search(r"Ans\.\s*\(?([a-dA-D1-4])\)?", raw)
#         ans_raw = answer_match.group(1).lower() if answer_match else None
#         correct_option = label_map.get(ans_raw, ans_raw) if ans_raw else None

#         # Option extraction (robust)
#         options = {}
#         option_pattern = r"\(\s*([a-dA-D1-4])\s*\)(.*?)(?=\(\s*[a-dA-D1-4]\s*\)|\\n|\\textbf\{Ans|$)"
#         for match in re.finditer(option_pattern, raw, re.DOTALL):
#             opt_raw, opt_text = match.group(1), match.group(2).strip()
#             opt = label_map.get(opt_raw.lower(), opt_raw.lower())
#             options[opt] = {
#                 f"{opt}-option-text": opt_text,
#                 f"{opt}-option-imageUrl": None,
#                 f"{opt}-option-imageDescription": None,
#                 f"{opt}-option-imageEmbedding": None
#             }

#         sol_match = re.search(r"Sol\.\\s*(.*)", raw, re.DOTALL)
#         solution_text = sol_match.group(1).strip() if sol_match else None

#         questions.append({
#             "QuestionID": f"Math-{start_index + i}",
#             "subject": "Mathematics",
#             "difficultyLevel": "medium",
#             "question": {
#                 "question-text": raw.split("\\begin")[0].strip(),
#                 "question-imageUrl": local_images[0] if local_images else None,
#                 "question-imageDescription": None,
#                 "question-imageEmbedding": None
#             },
#             "options": options,
#             "correctOption": correct_option,
#             "explanation": {
#                 "explanation-text": solution_text,
#                 "explanation-imageUrl": local_images[1] if len(local_images) > 1 else None,
#                 "explanation-imageDescription": None,
#                 "explanation-imageEmbedding": None
#             }
#         })

#     return questions


# def main():
#     with open(TEX_FILE, "r", encoding="utf-8") as f:
#         tex_text = f.read()

#     question_blocks = extract_question_blocks(tex_text)
#     print(f"[DEBUG] Total raw blocks: {len(question_blocks)}")

#     all_questions = []
#     index = 1

#     for i, block in enumerate(question_blocks):
#         print(f"[DEBUG] Block {i+1} preview:\n{block[:300]}...\n")
#         parsed_items = parse_question_items_in_block(block, index)
#         all_questions.extend(parsed_items)
#         index += len(parsed_items)

#     print(f"[DEBUG] Parsed valid questions: {len(all_questions)}")

#     with open("final_questions.json", "w", encoding="utf-8") as f:
#         json.dump(all_questions, f, indent=2, ensure_ascii=False)

#     print(f"[✓] Saved {len(all_questions)} questions to final_questions.json")



# if __name__ == "__main__":
#     main()

#-----------------------------------------------------------------------------------------------------

# generate_questions_json.py (final version for Mathpix-style LaTeX)

import os
import re
import json

TEX_DIR = "tex_extracted/2025_08_01_a0aba6599f5a23b77cb1g"
TEX_FILE = os.path.join(TEX_DIR, "2025_08_01_a0aba6599f5a23b77cb1g.tex")
IMAGE_DIR = os.path.join(TEX_DIR, "images")

label_map = {'1': 'a', '2': 'b', '3': 'c', '4': 'd', 'A': 'a', 'B': 'b', 'C': 'c', 'D': 'd'}

def extract_questions_from_tex(tex_text):
    """Extract all questions from the LaTeX text"""
    questions = []
    
    # Remove the document preamble and headers
    content_start = tex_text.find("\\section*{MATHEMATICS}")
    if content_start == -1:
        return questions
    
    math_content = tex_text[content_start:]
    
    # Split the content into lines and process line by line
    lines = math_content.split('\n')
    current_question = None
    current_content = []
    question_num = 1
    
    for line in lines:
        line = line.strip()
        
        # Check for \item
        if line.startswith('\\item'):
            # Save previous question if exists
            if current_question and current_content:
                questions.append((current_question, '\n'.join(current_content)))
            
            # Start new question
            current_question = question_num
            current_content = [line[5:].strip()]  # Remove \item
            question_num += 1
            
        # Check for numbered questions (1., 2., etc.)
        elif re.match(r'^\d+\.', line):
            # Save previous question if exists
            if current_question and current_content:
                questions.append((current_question, '\n'.join(current_content)))
            
            # Extract question number
            match = re.match(r'^(\d+)\.', line)
            if match:
                current_question = int(match.group(1))
                current_content = [line[match.end():].strip()]
                question_num = max(question_num, current_question + 1)
            
        # Continue adding content to current question
        elif current_question is not None:
            current_content.append(line)
    
    # Add the last question
    if current_question and current_content:
        questions.append((current_question, '\n'.join(current_content)))
    
    return questions

def extract_answer_and_solution(block):
    """Extract answer and solution from a question block"""
    # Look for answer pattern: Ans. (1), Ans. (a), etc.
    answer_pattern = r"Ans\.\s*\(?([a-dA-D1-4])\)?"
    answer_match = re.search(answer_pattern, block)
    answer_raw = answer_match.group(1) if answer_match else None
    correct_option = label_map.get(answer_raw, answer_raw.lower()) if answer_raw else None
    
    # Look for solution pattern: Sol. followed by content until next question or end
    solution_pattern = r"Sol\.\s*(.*?)(?=(?:\d+\.\s+|\\item\s+|\\section\*|\\end\{enumerate\}|\\begin\{enumerate\}|\\end\{document\}|$))"
    solution_match = re.search(solution_pattern, block, re.DOTALL)
    solution_text = solution_match.group(1).strip() if solution_match else None
    
    return correct_option, solution_text

def extract_options(block):
    """Extract multiple choice options from a question block"""
    options = {}
    
    # Look for options in format (1) option_text, (2) option_text, etc.
    # Stop at Ans. or next question
    option_pattern = r"\((\d)\)\s*(.*?)(?=(\(\d\)|Ans\.|$))"
    option_matches = re.findall(option_pattern, block, re.DOTALL)
    
    for opt_num, opt_text in option_matches:
        opt_label = label_map.get(opt_num, opt_num)
        # Clean up the option text
        clean_text = opt_text.strip()
        if clean_text:
            options[opt_label] = {
                f"{opt_label}-option-text": clean_text,
                f"{opt_label}-option-imageUrl": None,
                f"{opt_label}-option-imageDescription": None,
                f"{opt_label}-option-imageEmbedding": None
            }
    
    return options

def extract_image_paths(block):
    """Extract image paths from a question block"""
    image_paths = re.findall(r"\\includegraphics(?:\[.*?\])?{(.*?)}", block)
    local_images = [os.path.join(IMAGE_DIR, img).replace("\\", "/") for img in image_paths]
    return local_images

def extract_question_text(block):
    """Extract the main question text (before options)"""
    # Split at the first option to get the question text
    parts = re.split(r"\(\d\)", block)
    if len(parts) > 1:
        question_text = parts[0].strip()
    else:
        # If no options found, take everything before Ans.
        question_text = re.split(r"Ans\.", block)[0].strip()
    
    return question_text

def parse_question_block(question_num, question_text):
    """Parse a single question block into structured format"""
    correct_option, solution_text = extract_answer_and_solution(question_text)
    options = extract_options(question_text)
    image_paths = extract_image_paths(question_text)
    main_question_text = extract_question_text(question_text)
    
    return {
        "QuestionID": f"Math-{question_num}",
        "subject": "Mathematics",
        "difficultyLevel": "medium",
        "question": {
            "question-text": main_question_text,
            "question-imageUrl": image_paths[0] if len(image_paths) > 0 else None,
            "question-imageDescription": None,
            "question-imageEmbedding": None
        },
        "options": options,
        "correctOption": correct_option,
        "explanation": {
            "explanation-text": solution_text,
            "explanation-imageUrl": image_paths[1] if len(image_paths) > 1 else None,
            "explanation-imageDescription": None,
            "explanation-imageEmbedding": None
        }
    }

def main():
    with open(TEX_FILE, "r", encoding="utf-8") as f:
        tex_text = f.read()
    
    # Extract all questions
    question_blocks = extract_questions_from_tex(tex_text)
    
    all_questions = []
    for question_num, question_text in question_blocks:
        try:
            question_data = parse_question_block(question_num, question_text)
            all_questions.append(question_data)
            print(f"[✓] Parsed question {question_num}")
        except Exception as e:
            print(f"[✗] Error parsing question {question_num}: {e}")
    
    # Save to JSON
    with open("final_questions.json", "w", encoding="utf-8") as f:
        json.dump(all_questions, f, indent=2, ensure_ascii=False)
    
    print(f"[✓] Saved {len(all_questions)} questions to final_questions.json")

if __name__ == "__main__":
    main()
