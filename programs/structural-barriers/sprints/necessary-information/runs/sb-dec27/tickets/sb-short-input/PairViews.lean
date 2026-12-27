import Mathlib.Algebra.Module.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel

/-! Adapted from sb-constant/View.lean at
22a74dbec8575523faf3008000edecd18cd23a1a. A slot may now expose
any set of row labels, in particular all distinct pairs in a set. -/

noncomputable section
open Finset
open scoped BigOperators Classical
namespace PairViews
abbrev ArrayOf (U I X : Type) := I → U → I → X

variable {U I X : Type} [DecidableEq I] [AddCommGroup X]

def diag (j : I) (R : ArrayOf U I X) (u : U) := R j u j

def change (j : I) (G : U → Set I) (R : ArrayOf U I X) (x : U → X) :
    ArrayOf U I X :=
  fun l u i => if l = j ∧ i ∉ G u then R l u i + (x u - diag j R u) else R l u i

lemma newDiag (j : I) (G : U → Set I) (miss : ∀ u, j ∉ G u)
    (R : ArrayOf U I X) (x : U → X) : diag j (change j G R x) = x := by
  funext u
  simp [diag, change, miss u, add_comm]

lemma other (j : I) (G : U → Set I) (R : ArrayOf U I X) (x : U → X)
    (l : I) (ne : l ≠ j) : change j G R x l = R l := by
  funext u i
  simp [change, ne]

lemma twice (j : I) (G : U → Set I) (miss : ∀ u, j ∉ G u) (R : ArrayOf U I X)
    (x y : U → X) : change j G (change j G R x) y = change j G R y := by
  funext l u i
  by_cases h : l = j ∧ i ∉ G u
  · simp only [change, diag, if_pos h, miss u, not_false_eq_true, and_self,
      ↓reduceIte, true_and]
    abel
  · simp [change, h]

/-- Splitting out the diagonal is a bijection with the zero-diagonal
array times the full tuple of free slot values. -/
def splitDiag (j : I) (G : U → Set I) (miss : ∀ u, j ∉ G u) :
    ArrayOf U I X ≃ {R : ArrayOf U I X // diag j R = 0} × (U → X) where
  toFun R := (⟨change j G R 0, newDiag j G miss R 0⟩, diag j R)
  invFun p := change j G p.1.val p.2
  left_inv R := by
    change change j G (change j G R 0) (diag j R) = R
    rw [twice j G miss]
    funext l u i
    simp [change]
  right_inv := by
    rintro ⟨⟨R, hR⟩, x⟩
    refine Prod.ext (Subtype.ext ?_) (newDiag j G miss R x)
    change change j G (change j G R x) 0 = R
    rw [twice j G miss]
    funext l u i
    simp [change, hR]

variable {K : Type} [Field K] [Module K X] [Fintype U] [Fintype I]

def domain (K : Type) [Field K] (u : U) (g : Set I) :=
  {z : U → I → K // (∑ i, if i ∈ g then 0 else z u i) = 0}

def view (u : U) (g : Set I) (R : ArrayOf U I X) (z : domain K u g) (l : I) : X :=
  ∑ v, ∑ i, z.val v i • R l v i

theorem invisible (j : I) (G : U → Set I) (R : ArrayOf U I X) (u : U)
    (x y : U → X) (agree : ∀ v, v ≠ u → x v = y v) :
    view (K := K) u (G u) (change j G R x) = view u (G u) (change j G R y) := by
  funext z l
  refine sum_congr rfl fun v _ => ?_
  by_cases hv : v = u
  · subst v
    by_cases hl : l = j
    · subst l
      have same (a : U → X) : (∑ i, z.val u i • change j G R a j u i) =
          ∑ i, z.val u i • R j u i := by
        calc
          _ = ∑ i, (z.val u i • R j u i +
                    (if i ∈ G u then 0 else z.val u i) • (a u - diag j R u)) := by
            refine sum_congr rfl fun i _ => ?_
            by_cases h : i ∈ G u <;> simp [change, h, smul_add]
          _ = _ := by rw [sum_add_distrib, ← sum_smul, z.property, zero_smul, add_zero]
      rw [same, same]
    · rw [other j G R x l hl, other j G R y l hl]
  · simp only [change, agree v hv]


/-- An exposed row can be read at every slot. -/
def key [DecidableEq U] (K : Type) [Field K] (u v : U) (g : Set I) (i : I)
    (hi : i ∈ g) : domain K u g :=
  ⟨fun w l => if w = v ∧ l = i then 1 else 0, by
    refine sum_eq_zero fun l _ => ?_
    by_cases h : l = i
    · subst l
      simp [hi]
    · simp [h]⟩

theorem readDiag [DecidableEq U] (K : Type) [Field K] [Module K X]
    (u v : U) (g : Set I) (R : ArrayOf U I X) (i : I) (hi : i ∈ g) :
    view u g R (key K u v g i hi) i = diag i R v := by
  simp [view, diag, key, ite_and]

/-- Freeze a residual array. Every test of the restricted map factors
through the tuple of values with the corresponding slot deleted. -/
theorem factor (K : Type) [Field K] [Module K X] (j : I) (G : U → Set I)
    (R : ArrayOf U I X) (u : U) (test : (domain K u (G u) → I → X) → Bool) :
    ∃ b : ({v : U // v ≠ u} → X) → Bool, ∀ x : U → X,
      test (view u (G u) (change j G R x)) = b (fun v => x v.val) := by
  let extend (z : {v : U // v ≠ u} → X) (v : U) :=
    if h : v ≠ u then z ⟨v, h⟩ else 0
  refine ⟨fun z => test (view u (G u) (change j G R (extend z))), fun x => ?_⟩
  apply congrArg test
  apply invisible
  intro v h
  simp [extend, h]

variable {T : Type}

def pairs (S : Set T) : Set (T × T) :=
  {j | j.1 ∈ S ∧ j.2 ∈ S ∧ j.1 ≠ j.2}

/-- On a legal question, absence of a shared pair is equivalent to uniqueness. -/
theorem gate (S G : Set T) (i : T) (si : i ∈ S) (gi : i ∈ G) :
    (∀ j ∈ pairs S, j ∉ pairs G) ↔ (∀ a ∈ S, a ∈ G → a = i) := by
  constructor
  · intro h a sa ga
    by_contra hi
    exact h (a, i) ⟨sa, si, hi⟩ ⟨ga, gi, hi⟩
  · rintro h j ⟨sa, sb, ne⟩ ⟨ga, gb, _⟩
    exact ne ((h _ sa ga).trans (h _ sb gb).symm)

omit [Fintype U] in
/-- Every set of a sampled tuple can have its own unique common position. -/
theorem missPair (S : Set T) (G : U → Set T)
    (single : ∀ u, ∃ i, i ∈ S ∧ i ∈ G u ∧ (∀ a ∈ S, a ∈ G u → a = i))
    (j : T × T) (yes : j ∈ pairs S) : ∀ u, j ∉ pairs (G u) := by
  intro u
  obtain ⟨i, si, gi, unique⟩ := single u
  exact (gate S (G u) i si gi).mpr unique j yes

#print axioms gate
#print axioms readDiag
#print axioms factor
#print axioms missPair
#print axioms splitDiag
#print axioms other
#print axioms invisible
end PairViews
