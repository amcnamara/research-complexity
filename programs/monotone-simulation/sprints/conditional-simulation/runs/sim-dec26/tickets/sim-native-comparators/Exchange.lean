import Mathlib.Data.Fintype.Powerset

/-! Disjoint comparisons on doubled labels. A comparison of two copies
of the same label is represented by two raw outputs. -/
namespace NativeComparator
open Finset

inductive Wire (E : Type*) where
  | raw (a : E)
  | low (a b : E)
  | high (a b : E)

variable {E L : Type*}

def value (x : E → Prop) : Wire E → Prop
  | .raw a => x a
  | .low a b => x a ∧ x b
  | .high a b => x a ∨ x b

def paired (e f : E) : Wire E → Prop
  | .raw _ => False
  | .low a b | .high a b => (a = e ∧ b = f) ∨ (b = e ∧ a = f)

def certifies (e : E) : Wire E → Prop
  | .raw a => a = e
  | .low a b => a = e ∨ b = e
  | .high _ _ => False

theorem sound {w : Wire E} {x : E → Prop} {e : E}
    (h : certifies e w) (ok : value x w) : x e := by
  cases w with
  | raw a => exact (show a = e from h) ▸ (show x a from ok)
  | low a b =>
    rcases h with rfl | rfl
    · exact ok.1
    · exact ok.2
  | high => exact False.elim h

/-- If only e can fall, and all its partners are high at the end,
a disappearing output must be a certificate for e. -/
theorem loss {x y : E → Prop} {e : E} {w : Wire E}
    (changes : ∀ a, x a → a = e ∨ y a)
    (ready : ∀ f, paired e f w → y f)
    (on : value x w) (off : ¬ value y w) : certifies e w := by
  cases w with
  | raw a => exact (changes a on).resolve_right off
  | low a b =>
    rcases changes a on.1 with he | ha
    · exact Or.inl he
    rcases changes b on.2 with he | hb
    · exact Or.inr he
    exact (off ⟨ha, hb⟩).elim
  | high a b =>
    apply off
    rcases on with ha | hb
    · rcases changes a ha with he | hy
      · exact Or.inr (ready b (Or.inl ⟨he, rfl⟩))
      · exact Or.inl hy
    · rcases changes b hb with he | hy
      · exact Or.inl (ready a (Or.inr ⟨he, rfl⟩))
      · exact Or.inr hy

/-- Active links of one physical clique, including every used data output.
Constant positions of the clique are unchanged. -/
theorem required {x y : E → Prop} {e : E} (wire : L → Wire E) (active : L → Prop)
    (changes : ∀ a, x a → a = e ∨ y a)
    (ready : ∀ l f, paired e f (wire l) → y f)
    (on : ∀ l, active l → value x (wire l))
    (killed : ¬ ∀ l, active l → value y (wire l)) :
    ∃ l, active l ∧ certifies e (wire l) := by
  classical
  by_contra bad
  apply killed
  intro l hl
  by_contra off
  exact bad ⟨l, hl, loss changes (ready l) (on l hl) off⟩

/-- When e has no pass-through and all of its partners start low, moving
its one to each partner can only increase the sorted vector. -/
theorem dominates {x y : E → Prop} {e : E} {w : Wire E}
    (changes : ∀ a, x a → a = e ∨ y a)
    (mixed : w ≠ Wire.raw e)
    (mates : ∀ f, paired e f w → ¬ x f ∧ y f)
    (on : value x w) : value y w := by
  classical
  by_contra off
  have h := loss changes (fun f h => (mates f h).2) on off
  cases w with
  | raw a => exact mixed (congrArg Wire.raw h)
  | low a b =>
    rcases h with ha | hb
    · exact (mates b (Or.inl ⟨ha, rfl⟩)).1 on.2
    · exact (mates a (Or.inr ⟨hb, rfl⟩)).1 on.1
  | high => exact h

/-- On free coordinates from an independent set of the comparison graph,
each output is constant or a single free bit. If every one-bit deletion
kills the chosen witness, its site pattern determines all the free bits. -/
theorem distinguish {I P : Type*} [DecidableEq I] [Fintype P]
    (words : Finset (Finset I)) (pat : Finset I → Finset P)
    (active : Finset P → L → Prop) (out : Finset I → L → Prop)
    (unary : ∀ l i S T, i ∉ T → out S l → out T l → out (S.erase i) l)
    (ok : ∀ S ∈ words, ∀ l, active (pat S) l → out S l)
    (kill : ∀ S ∈ words, ∀ i ∈ S, ¬ ∀ l, active (pat S) l → out (S.erase i) l) :
    words.card ≤ 2^Fintype.card P := by
  have sub (S) (hs : S ∈ words) (T) (ht : T ∈ words) (same : pat S = pat T) :
      S ⊆ T := by
    intro i hi
    by_contra no
    apply kill S hs i hi
    intro l hl
    exact unary l i S T no (ok S hs l hl) (ok T ht l (same ▸ hl))
  rw [← Fintype.card_finset, ← card_univ]
  exact card_le_card_of_injOn pat (fun _ _ => mem_univ _) (fun S hs T ht same =>
    Subset.antisymm (sub S hs T ht same) (sub T ht S hs same.symm))

/-- Equal neighboring sums on a cycle of length 2r+1 give equal values.
The inputs are written as periodic natural-valued sequences. -/
theorem odd_cycle (x y : ℕ → ℕ) (r : ℕ)
    (hx : ∀ i, x (i + (2*r+1)) = x i) (hy : ∀ i, y (i + (2*r+1)) = y i)
    (pairs : ∀ i, x i + x (i+1) = y i + y (i+1)) : ∀ i, x i = y i := by
  have step (i j : ℕ) : x (i+2*j) + y i = y (i+2*j) + x i := by
    induction j with
    | zero => simp [Nat.add_comm]
    | succ j ih =>
      rw [show i+2*(j+1) = i+2*j+1+1 by omega]
      have h₁ := pairs (i+2*j)
      have h₂ := pairs (i+2*j+1)
      omega
  intro i
  have h := step i r
  have p := pairs (i+2*r)
  rw [Nat.add_assoc, hx, hy] at p
  omega

/-- Exact support containment suffices on a common-weight layer if
the target is constant on fibers of the compared vector. -/
theorem same_weight {X P : Type*} {d : ℕ} (domain : X → Prop) (f : X → Prop)
    (vec : X → Finset P) (weight : ∀ a, domain a → (vec a).card = d)
    (fiber : ∀ a b, domain a → domain b → vec a = vec b → f a → f b)
    (x : X) (hx : domain x) :
    (∃ a, domain a ∧ f a ∧ vec a ⊆ vec x) ↔ f x := by
  constructor
  · rintro ⟨a, ha, yes, sub⟩
    exact fiber a x ha hx (eq_of_subset_of_card_le sub
      (by rw [weight a ha, weight x hx])) yes
  · exact fun yes => ⟨x, hx, yes, Subset.rfl⟩

#print axioms sound
#print axioms loss
#print axioms required
#print axioms dominates
#print axioms distinguish
#print axioms odd_cycle
#print axioms same_weight
end NativeComparator
