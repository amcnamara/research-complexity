import Mathlib.Order.WellFoundedSet
import Mathlib.Data.Fintype.Option
import Mathlib.Data.List.OfFn
import Selection
import Colors

/-!
A row may be replaced, but one requested entry must survive. Store the
entire entry at one position in the letter alphabet and flag the column
position. The pair condition is hereditary even if either tag is lost.

Selection and Colors are built from the exact revisions in review.md.
-/
namespace Marked

variable {A B : Type}

lemma forget {w v : List A} (h : List.SublistForall₂ Eq w v) : w.Sublist v := by
  induction h with
  | nil => exact List.nil_sublist _
  | cons eq _ ih => cases eq; exact ih.cons₂ _
  | cons_right _ ih => exact ih.cons _

theorem words (A : Type) [Finite A] : Colors.wqo A := by
  have base : (Set.univ : Set A).PartiallyWellOrderedOn Eq :=
    Set.finite_univ.partiallyWellOrderedOn
  have lists := Set.PartiallyWellOrderedOn.partiallyWellOrderedOn_sublistForall₂ Eq base
  intro f
  obtain ⟨i, j, lt, h⟩ := lists (fun i => ⟨f i, fun _ _ => Set.mem_univ _⟩)
  exact ⟨i, j, lt, forget h⟩

-- Use one spare index to read the unary data of the last selected site.
theorem simultaneous (C B : Type) [Finite C] [Finite B] [Nonempty B] (m : ℕ) :
    ∃ N, Colors.selection C B m N := by
  classical
  letI := Fintype.ofFinite C
  letI := Fintype.ofFinite B
  obtain ⟨N, uniform⟩ := ShortSelection.selection ((C → B) × (C → C → B × B)) 2 (m+1)
  refine ⟨N, fun one two => ?_⟩
  obtain ⟨x, inc, c, same⟩ := uniform (fun a => (one (a 0), two (a 0) (a 1)))
  have pair (i j : ℕ) (ij : i < j) (hj : j ≤ m) : (one (x i), two (x i) (x j)) = c := by
    let z : ℕ → ℕ := fun n => if n = 0 then i else j
    have good : ShortSelection.Inc 2 (m+1) z := by
      constructor
      · intro a _
        dsimp [z]
        split <;> omega
      · intro a b ab hb
        have ha : a = 0 := by omega
        have eb : b = 1 := by omega
        simpa [ha, eb, z] using ij
    exact same z good
  refine ⟨x, c.1, c.2, ?_, ?_⟩
  · intro i hi
    exact ⟨inc.bound i (by omega), congrArg Prod.fst (pair i m hi le_rfl)⟩
  · intro i j ij hj
    exact ⟨inc.lt i j ij (by omega), congrArg Prod.snd (pair i j ij hj.le)⟩

abbrev Tag (A B : Type) := A × Option B × Bool
abbrev Row (B : Type) := ℕ → ℕ → B

-- No promise on the number of tags. If only one kind remains, the
-- implication imposes no constraint. Repeated positions are permitted.
def decorated (H : List A → Row B → Prop) (v : List (Tag A B)) (d : Row B) :=
  H (v.map Prod.fst) d ∧
    ∀ i j x y, i < v.length → j < v.length →
      v[i]? = some x → v[j]? = some y →
      ∀ b, x.2.1 = some b → y.2.2 = true → d i j = b

lemma inherited {H : List A → Row B → Prop} (closed : Colors.hereditary H) :
    Colors.hereditary (decorated H) := by
  intro w v d pos h sub lt
  constructor
  · apply closed _ _ d pos h.1
    · intro i hi
      obtain ⟨b, r⟩ := sub i (by simpa using hi)
      exact ⟨by simpa using b, by simp only [List.getElem?_map, r]⟩
    · intro i j ij hj
      exact lt _ _ ij (by simpa using hj)
  · intro i j x y hi hj xi yj
    obtain ⟨bi, ri⟩ := sub i hi
    obtain ⟨bj, rj⟩ := sub j hj
    exact h.2 _ _ x y bi bj (ri.trans xi) (rj.trans yj)

def mark (w : List A) (i j : ℕ) (b : B) : List (Tag A B) :=
  List.ofFn fun k : Fin w.length =>
    (w[k.val], if k.val = i then some b else none, decide (k.val = j))

lemma erase (w : List A) (i j : ℕ) (b : B) : (mark w i j b).map Prod.fst = w := by
  rw [mark, List.map_ofFn]
  exact List.ofFn_getElem w

lemma prescribe {H : List A → Row B → Prop} {w : List A} {d : Row B} (h : H w d)
    (i j : ℕ) : decorated H (mark w i j (d i j)) d := by
  refine ⟨by rw [erase]; exact h, ?_⟩
  intro a c x y ha hc ax cy b xb yt
  simp only [mark, List.length_ofFn] at ha hc
  simp only [mark, List.getElem?_ofFn, dif_pos ha, dif_pos hc, Option.some.injEq] at ax cy
  subst x y
  simp only [decide_eq_true_eq] at yt
  subst c
  by_cases eq : a = i
  · subst a
    simpa using xb
  · simp [eq] at xb

lemma retain {H : List A → Row B → Prop} {w : List A} {d : Row B}
    {i j : ℕ} {b : B} (h : decorated H (mark w i j b) d)
    (hi : i < w.length) (hj : j < w.length) : H w d ∧ d i j = b := by
  refine ⟨by simpa only [erase] using h.1, ?_⟩
  apply h.2 i j (w[i], some b, decide (i = j))
    (w[j], if j = i then some b else none, true)
  · simpa [mark] using hi
  · simpa [mark] using hj
  · simp [mark, List.getElem?_ofFn, hi]
  · simp [mark, List.getElem?_ofFn, hj]
  · rfl
  · rfl

-- One common palette for all words, all starting rows and every choice
-- of the entry to be kept. For an unrestricted replacement use i = j =
-- w.length. The expansion d' and table T can depend on the request.
theorem replace [Finite A] [Inhabited A] [Finite B] [Nonempty B]
    (H : List A → Row B → Prop) (closed : Colors.hereditary H) :
    ∃ (C : Type), Finite C ∧ Nonempty C ∧
      ∀ (w : List A) (d : Row B), H w d → ∀ i j : ℕ,
        ∃ (d' : Row B) (color : ℕ → C) (T : C → C → Ordering → B),
          H w d' ∧ (i < w.length → j < w.length → d' i j = d i j) ∧
          ∀ x y, x < w.length → y < w.length →
            d' x y = T (color x) (color y) (compare x y) := by
  classical
  letI := Fintype.ofFinite A
  letI := Fintype.ofFinite B
  obtain ⟨s, pos, all⟩ := Colors.rowBound (words (Tag A B))
    (fun a => simultaneous (Fin a × Tag A B) B) (decorated H) (inherited closed)
  refine ⟨Fin s × Tag A B, inferInstance, ⟨(⟨0, pos⟩, default)⟩, ?_⟩
  intro w d h i j
  obtain ⟨d', color, T, ok, formula⟩ := all _ ⟨d, prescribe h i j⟩
  exact ⟨d', color, T, by simpa only [erase] using ok.1,
    fun hi hj => (retain ok hi hj).2,
    fun x y hx hy => formula x y (by simpa [mark] using hx) (by simpa [mark] using hy)⟩

#print axioms words
#print axioms simultaneous
#print axioms inherited
#print axioms replace
end Marked
