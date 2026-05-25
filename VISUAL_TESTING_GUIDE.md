# DNA Sequence Analyzer - Visual Testing Guide

## Quick Visual Test (5 minutes)

Follow these steps to see the app working visually.

---

## Step 1: Start the App

Open PowerShell and run:
```powershell
cd "C:\AI\Sample\DNA Sequence Analyzer"
python -m streamlit run app.py
```

**What you should see:**
- Terminal shows: `Local URL: http://localhost:8501`
- Browser automatically opens to the app
- Clean, modern interface with DNA theme

---

## Step 2: Input Section (Top of Page)

You should see:

```
🧬 DNA Sequence Analyzer
Understand how mutations affect genes

[Two columns:]
Left: "Healthy DNA Sequence"  |  Right: "Mutated DNA Sequence"
[Text input boxes]             |  [Text input boxes]

[Buttons:]
📁 Upload FASTA    🔍 Analyze Sequences
```

**Visual Test:**
1. Click in the left text box
2. Paste this: `ATGATCGTAGCTGACTAGC`
3. Click in the right text box  
4. Paste this: `ATGATCGTAGCTGACTAAC`
5. Click "Analyze Sequences"

---

## Step 3: Results Section (Expandable Cards)

After clicking analyze, you should see:

### **Results Card 1: RNA Translation**
```
✓ Healthy RNA
AUGAUCGUAGCUGACUAGC

✓ Mutated RNA
AUGAUCGUAGCUGACUAAC
```
*(Notice T became U)*

### **Results Card 2: Protein Translation**
```
Healthy Protein (by amino acid):
Met-Ile-Val-Leu-Thr-Ser-...

Mutated Protein (by amino acid):
Met-Ile-Val-Leu-Thr-Asn-...
```
*(Notice amino acids might be different)*

### **Results Card 3: Mutation Analysis**
```
🔴 MUTATIONS FOUND: 1

Type: Substitution
Position: 17
Change: G → A
Effect: Missense (protein changed)
```

### **Results Card 4: Visual Comparison**
```
[Color-coded sequences side-by-side]
Healthy: ATGATCGTAGCTGACTAGC
Mutated: ATGATCGTAGCTGACTAAC
            Position 17: G→A
```

### **Results Card 5: Codon Comparison**
```
[Table showing codon-by-codon protein differences]
Position | Healthy | Mutated | Amino Acids
   ...   |   ...   |   ...   |    ...
```

### **Results Card 6: Mutation Table**
```
[DataFrame showing all mutations with details]
Type | Position | Healthy | Mutated | Effect
...  |   ...    |   ...   |   ...   |  ...
```

### **Results Card 7: Charts**
```
[Bar chart showing mutation type counts]
[Other visualizations]
```

---

## Step 4: Export Section (Bottom)

You should see three download buttons:

```
📥 Download Results As:
[CSV Button]  [PDF Button]  [TXT Button]
```

**Visual Test:**
1. Click "PDF Button"
2. A PDF file downloads with a professional report
3. Open the PDF - should show:
   - Title page
   - Input sequences
   - Analysis results
   - Mutation details
   - Charts/visualizations

---

## Step 5: Classroom Mode Toggle (Sidebar)

On the left side, you should see:

```
ℹ️ Classroom Mode
[Toggle Switch: OFF]

"Enable beginner-friendly explanations for students"
```

**Visual Test:**
1. Click the toggle to turn it ON
2. Results cards now show additional explanations
3. Language becomes simpler
4. More educational details added

---

## Visual Test Scenarios

### Scenario A: Quick Substitution
**Input:**
```
Healthy: ATGATCGTACGTGACTAGC
Mutated: ATGATCGTACGTGACTAAC
```
**Expected:**
- 1 substitution found (G→A at position 17)
- Clearly highlighted in red
- Mutation effect shown (Missense or Silent)

### Scenario B: Insertion
**Input:**
```
Healthy: ATGATCGTACG
Mutated: ATGATCGTATCACG
```
**Expected:**
- 1 insertion found (TA added)
- Blue highlight showing insertion
- Protein likely different length

### Scenario C: Multiple Mutations
**Input:**
```
Healthy: ATGATCGTACGTGACTAGCTAGC
Mutated: ATGAACGTACGTGACTAACTAGC
```
**Expected:**
- Multiple mutations found
- Each highlighted differently
- Summary table showing counts

---

## Visual Checks Checklist

### Layout & Design
- [ ] App title and emoji visible at top
- [ ] Two-column input section looks balanced
- [ ] Results cards are expandable/collapsible
- [ ] Color scheme is modern (blues, greens, reds)
- [ ] Text is readable (not too small)

### Functionality
- [ ] Can paste sequences in text boxes
- [ ] "Analyze Sequences" button works
- [ ] Results appear after clicking analyze
- [ ] All cards expand and collapse smoothly
- [ ] Sequences are color-highlighted correctly

### Results Accuracy
- [ ] RNA correctly shows U instead of T
- [ ] Protein shows correct amino acids
- [ ] Mutations correctly identified
- [ ] Positions are accurate
- [ ] Effects (silent/missense) are reasonable

### Export Features
- [ ] PDF downloads successfully
- [ ] PDF is readable and formatted nicely
- [ ] CSV downloads and opens in Excel
- [ ] TXT file has readable format
- [ ] All exports contain expected data

### Classroom Mode
- [ ] Toggle visible in sidebar
- [ ] Explanations appear when ON
- [ ] Explanations are simple language
- [ ] Toggle OFF hides explanations

---

## File Upload Visual Test

**Test with Sample FASTA Files:**

1. Click "Choose Files" button
2. Navigate to: `C:\AI\Sample\DNA Sequence Analyzer\data\`
3. Select `sample_healthy.fasta` AND `sample_mutated.fasta`
4. Click "Analyze Sequences"

**Expected:**
- Both files upload successfully
- Results show for FASTA sequences
- Demonstrates it works with real biology file format

---

## Visual Test: Different Mutations

### Test 1: Same Sequences (No Mutations)
**Input:**
```
Healthy: ATGATCGTACG
Mutated: ATGATCGTACG
```
**Expected Visual:**
- Message: "No mutations found"
- Both proteins identical
- No highlights shown

### Test 2: Single Base Substitution
**Input:**
```
Healthy: ATGATCGTACG
Mutated: ATGATTGTACG
```
**Expected Visual:**
- Red highlight on mutation
- Shows exact position
- Protein differs by 1 amino acid

### Test 3: Stop Codon Introduced
**Input:**
```
Healthy: ATGATCGTACGTAGC
Mutated: ATGATCGTACGTAAC
```
**Expected Visual:**
- Effect might show "Nonsense"
- Protein truncated
- Stop codon highlighted

---

## PowerPoint Visual Review

Open the presentation file:

```
c:\AI\Sample\DNA Sequence Analyzer\PRESENTATION_DNA_ANALYZER.pptx
```

**Visual Checklist:**

Slide 1: Title Slide
- [ ] Title visible and large
- [ ] Subtitle shows
- [ ] DNA emoji shows 🧬

Slides 2-9: Biology Content
- [ ] Text readable at distance
- [ ] Each slide has clear title
- [ ] Font sizes appropriate
- [ ] Color scheme consistent

Slides 10-17: Tool & Demo
- [ ] Structure is clear
- [ ] Explanations are digestible
- [ ] Bullet points aren't too dense

Slide 21: Closing
- [ ] Q&A slide is prominent
- [ ] Color matches theme

---

## Complete Visual Workflow (10 minutes)

1. **Start app** (30 seconds)
   ```powershell
   python -m streamlit run app.py
   ```

2. **Test input** (1 minute)
   - Paste sample sequences
   - Click Analyze

3. **Review results visually** (3 minutes)
   - Check each card
   - Verify colors
   - Read output

4. **Test export** (2 minutes)
   - Download PDF
   - Download CSV
   - Check files are readable

5. **Test classroom mode** (1 minute)
   - Toggle ON
   - Toggle OFF
   - Notice explanation differences

6. **Try different mutations** (2 minutes)
   - Test insertion
   - Test deletion
   - Test multiple changes

7. **Test file upload** (1 minute)
   - Upload sample FASTA files
   - Verify results

---

## What Good Visual Results Look Like

✅ **Good:**
- Sequences are easy to read in monospace font
- Mutations are highlighted in contrasting colors
- Results organize into logical sections
- Protein sequences show clearly
- Charts render properly
- Export files are well-formatted
- Everything loads quickly
- No error messages

❌ **Problems (if you see these):**
- Text overlapping or cut off
- Colors not visible/readable
- Results section blank
- Export files don't open
- Error messages in results
- Very slow loading
- Misaligned columns

---

## Quick Visual Test Command

**TL;DR Version - 5 minute test:**

```powershell
# Navigate to project
cd "C:\AI\Sample\DNA Sequence Analyzer"

# Start app
python -m streamlit run app.py

# In browser that opens:
# 1. Paste: ATGATCGTAGCTGACTAGC (healthy)
# 2. Paste: ATGATCGTAGCTGACTAAC (mutated)
# 3. Click "Analyze Sequences"
# 4. Look at results - should show 1 mutation found
# 5. Try downloading PDF
# 6. Toggle "Classroom Mode" ON to see explanation text
```

**Success:** If you see results with color highlights and can download PDF, you're good to present! ✅

---

## Taking Screenshots (For Backup)

If you want backup screenshots for your presentation:

1. After analyzing, take screenshot of results
2. Save to: `C:\AI\Sample\DNA Sequence Analyzer\screenshots\`
3. Use as backup if live demo has tech issues

**Key screenshots to capture:**
- Results overview (all cards collapsed)
- RNA/Protein translation cards
- Mutation analysis with highlights
- PDF export page
- Classroom mode explanation

---

## Troubleshooting Visual Issues

**Issue: App won't open**
→ Check Python is installed: `python --version`
→ Check dependencies: `pip install -r requirements.txt`

**Issue: Sequences won't analyze**
→ Make sure text is UPPERCASE
→ Make sure no spaces at start/end
→ Refresh browser page

**Issue: Results look wrong**
→ Check sequences are valid DNA (only ATCG)
→ Try with the sample sequences first
→ Restart app

**Issue: Export doesn't work**
→ Allow pop-ups in browser
→ Check browser's download folder
→ Try different export format

---

## Visual Testing Notes for Presentation

After your visual test, jot down:

- [ ] Approximate time results take to appear
- [ ] Any surprising/cool visual elements
- [ ] Exact position numbers for demo (in case you want to reference them)
- [ ] Best sequences to use for live demo
- [ ] Any lag or delays to note
- [ ] PDF appearance quality to confirm with students

---

## You're Ready When:

✅ App starts without errors  
✅ Can paste sequences and analyze them  
✅ Results cards display with proper colors  
✅ Proteins show as amino acid chains  
✅ Mutations are highlighted visually  
✅ At least one export format works  
✅ Classroom mode toggle works  
✅ You can describe what you see  

**Then you're ready to present!** 🧬
