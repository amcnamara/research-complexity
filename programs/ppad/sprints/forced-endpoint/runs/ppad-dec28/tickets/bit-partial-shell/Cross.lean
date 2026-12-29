import Mathlib.Data.Fintype.Prod

/- A segment takes all its variable inputs from one of the two players.
   The stream contains one state after every segment.
   Double-agreement inputs may have either output. -/
namespace ShellCross

variable {A Q : Type}

abbrev Pair (A : Type) := A × A
abbrev Round (A Q : Type) := Bool × (Q → Pair A → Q)

def next (q : Q) (r : Round A Q) (x y : Pair A) :=
  r.2 q (if r.1 then x else y)

def run : List (Round A Q) → Q → Pair A → Pair A → Q
  | [], q, _, _ => q
  | r :: rs, q, x, y => run rs (next q r x y) x y

def trace : List (Round A Q) → Q → Pair A → List Q
  | [], _, _ => []
  | r :: rs, q, x =>
    let u := r.2 q x
    u :: trace rs u x

theorem replay (rs : List (Round A Q)) (q : Q) (x y : Pair A)
    (h : trace rs q x = trace rs q y) :
    run rs q x y = run rs q x x ∧ run rs q x x = run rs q y y := by
  induction rs generalizing q with
  | nil => exact ⟨rfl, rfl⟩
  | cons r rs ih =>
    simp only [trace, List.cons.injEq] at h
    have he : next q r x y = r.2 q x := by
      unfold next
      split
      · rfl
      · exact h.1.symm
    have ht := h.2
    rw [← h.1] at ht
    simp only [run, he, show next q r x x = r.2 q x by simp [next],
               show next q r y y = r.2 q y by simp [next], ← h.1]
    exact ih (r.2 q x) ht

/-- For bit vectors with a selected red vertex at xᵢ and blue at
    the complement of yᵢ, independence means x ⊆ y. -/
def good {I : Type} (x y : I → Bool) := ∀ i, ¬ (x i = true ∧ y i = false)

theorem equality {I : Type} (x y : I → Bool) :
    (good x y ∧ good y x) ↔ x = y := by
  constructor
  · rintro ⟨h, k⟩
    funext i
    specialize h i
    specialize k i
    cases e : x i <;> cases f : y i <;> simp_all
  · rintro rfl
    simp [good]

/-- Whenever exactly one group passes, the decision must say which.
    Testing both directions of a cross suffices. -/
theorem bound {P : Type} [Fintype P] [Fintype A] (alive : 0 < Fintype.card A)
    (rs : List (Round A Q)) (q : Q) (out : Q → Bool)
    (pass : A → A → Prop)
    (diag : ∀ x y, (pass x y ∧ pass y x) ↔ x = y)
    (correct : ∀ x y : Pair A,
      (pass x.1 y.1 → ¬ pass x.2 y.2 → out (run rs q x y) = true) ∧
      (¬ pass x.1 y.1 → pass x.2 y.2 → out (run rs q x y) = false))
    (record : Pair A → P)
    (same : ∀ x y, record x = record y → trace rs q x = trace rs q y) :
    Fintype.card A ≤ Fintype.card P := by
  classical
  let verdict := fun x => out (run rs q x x)
  let encode := fun x : Pair A => (record x, if verdict x then x.2 else x.1)
  have inj : Function.Injective encode := by
    intro x y e
    have h := same x y (congrArg Prod.fst e)
    obtain ⟨xy, d⟩ := replay rs q x y h
    have yx := (replay rs q y x h.symm).1.trans d.symm
    have key : (if verdict x then x.2 else x.1) =
        (if verdict y then y.2 else y.1) := congrArg Prod.snd e
    have dd : verdict y = verdict x := congrArg out d.symm
    rw [dd] at key
    cases hv : verdict x with
    | false =>
      simp [hv] at key
      have both := (diag _ _).mpr key
      apply Prod.ext key
      apply (diag _ _).mp
      constructor
      · by_contra hx
        have hc := (correct x y).1 both.1 hx
        rw [xy] at hc
        exact Bool.noConfusion (hc.symm.trans hv)
      · by_contra hy
        have hc := (correct y x).1 both.2 hy
        rw [yx] at hc
        exact Bool.noConfusion (hc.symm.trans hv)
    | true =>
      simp [hv] at key
      have both := (diag _ _).mpr key
      refine Prod.ext ?_ key
      apply (diag _ _).mp
      constructor
      · by_contra hx
        have hc := (correct x y).2 hx both.1
        rw [xy] at hc
        exact Bool.noConfusion (hc.symm.trans hv)
      · by_contra hy
        have hc := (correct y x).2 hy both.2
        rw [yx] at hc
        exact Bool.noConfusion (hc.symm.trans hv)
  have n := Fintype.card_le_of_injective _ inj
  simp only [Pair, Fintype.card_prod] at n
  exact Nat.le_of_mul_le_mul_right n alive

#print axioms equality
#print axioms replay
#print axioms bound
end ShellCross
