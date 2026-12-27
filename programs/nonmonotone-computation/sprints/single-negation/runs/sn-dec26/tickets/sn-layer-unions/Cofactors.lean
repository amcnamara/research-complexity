import Std

/-! Unnormalized counts on a joint sample with arbitrary multiplicities.
The two instances of the separator estimate are premises. They use the
same trial list. Independence is needed only to justify their marginal laws. -/
namespace LayerUnion

variable {W : Type}
structure Trial (W : Type) where
  sparse : W
  thin : W
  full : W

abbrev Bit (W : Type) := W → Bool

def first (C : Bit W) (ts : List (Trial W)) :=
  10 * ts.countP (fun t => C t.sparse) ≤ ts.length ∨
    9 * ts.length ≤ 10 * ts.countP (fun t => C t.thin)

def second (C : Bit W) (ts : List (Trial W)) (join : W → W → W) (ok : Bit W) :=
  10 * ts.countP (fun t => C (join t.thin t.sparse) && ok (join t.thin t.sparse)) ≤
    ts.length ∨ 9 * ts.length ≤ 10 * ts.countP (fun t => C t.full)

theorem monotone_count {α : Type} (l : List α) (p q : α → Bool)
    (incl : ∀ a, a ∈ l → p a = true → q a = true) :
    l.countP p ≤ l.countP q := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have := ih (fun x hx => incl x (by simp [hx]))
    have h := incl a (by simp)
    simp only [List.countP_cons]
    cases hp : p a
    · simp; omega
    · simp [h hp]; omega

theorem joint {α : Type} (l : List α) (p q r : α → Bool)
    (incl : ∀ a, a ∈ l → p a = true → q a = true → r a = true) :
    l.countP p + l.countP q ≤ l.length + l.countP r := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have := ih (fun x hx => incl x (by simp [hx]))
    have h := incl a (by simp)
    simp only [List.countP_cons, List.length_cons]
    cases hp : p a <;> cases hq : q a <;> cases hr : r a <;>
      simp [hp, hq, hr] at h ⊢ <;> omega

theorem obstruction (ts : List (Trial W)) (join : W → W → W)
    (f G A D ok : Bit W)
    (source : ∀ x, f x = if G x then A x else D x)
    (pos : ∀ x, A x = true → D x = true)
    (guard : ∀ x y, G x = true → G (join x y) = true)
    (mono : ∀ x y, f y = true → f (join x y) = true)
    (neg : ∀ t ∈ ts, f t.thin = false ∧ f t.full = false)
    (likely : 9 * ts.length < 10 * ts.countP
      (fun t => f t.sparse && ok (join t.thin t.sparse)))
    (high : first D ts) (low : second A ts join ok) : False := by
  let good := fun t : Trial W => f t.sparse && ok (join t.thin t.sparse)
  have inc : ts.countP good ≤ ts.countP (fun t => D t.sparse) := by
    apply monotone_count
    intro t _ ht
    have h := (Bool.and_eq_true _ _).mp ht |>.1
    rw [source] at h
    split at h
    · exact pos _ h
    · exact h
  have both := joint ts good (fun t => D t.thin)
    (fun t => A (join t.thin t.sparse) && ok (join t.thin t.sparse)) (by
      intro t mem hg hd
      obtain ⟨hu, ho⟩ := (Bool.and_eq_true _ _).mp hg
      have hn := (neg t mem).1
      rw [source] at hn
      have gate : G t.thin = true := by
        cases h : G t.thin <;> simp [h, hd] at hn ⊢
      have hf := mono t.thin t.sparse hu
      rw [source, if_pos (guard _ _ gate)] at hf
      exact (Bool.and_eq_true _ _).mpr ⟨hf, ho⟩)
  have none : ts.countP (fun t => A t.full) ≤ ts.countP (fun _ => false) := by
    apply monotone_count
    intro t mem ht
    have hn := (neg t mem).2
    rw [source] at hn
    simp [ht, pos _ ht] at hn
  rw [show ts.countP (fun _ => false) = 0 by simp] at none
  change 9 * ts.length < 10 * ts.countP good at likely
  have cap : ts.countP good ≤ ts.length := List.countP_le_length
  unfold first at high
  unfold second at low
  omega

#print axioms obstruction
end LayerUnion
