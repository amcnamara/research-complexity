import Std

namespace DegreeFibre

-- Trace interface adapted from lb-global-orbits/Chain.lean.
-- At a fixed prefix all intervening positive logic is monotone on rows.
def Ordered (p : Nat → Nat) (x : Nat → Bool) : Prop :=
  ∀ i j, i ≤ j → p i = p j → (x i).toNat ≤ (x j).toNat

inductive Trace : Nat → (Nat → Nat) → Prop
  | start : Trace 0 (fun _ => 0)
  | append {r : Nat} {p : Nat → Nat} (prev : Trace r p)
      {x : Nat → Bool} (pos : Ordered p x) :
      Trace (r+1) (fun i => 2*p i + (x i).toNat)

theorem bounds {r p} (t : Trace r p) :
    (∀ i, p i < 2^r) ∧ (∀ i j, i ≤ j → p i ≤ p j) := by
  induction t with
  | start => simp
  | @append r p _ x pos ih =>
    constructor
    · intro i
      have := ih.1 i
      change 2*p i + (x i).toNat < 2^(r+1)
      rw [Nat.pow_succ]
      cases x i <;> simp <;> omega
    · intro i j hij
      change 2*p i + (x i).toNat ≤ 2*p j + (x j).toNat
      have := ih.2 i j hij
      by_cases h : p i = p j
      · have hx := pos i j hij h
        omega
      · cases x i <;> cases x j <;> simp <;> omega

-- Each downward pair contributes one error for a false first answer and
-- one for a true second answer. The two exterior rows are ignored.
def misses (out : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i+1 => misses out i + (!out (2*i+1)).toNat + (out (2*i+2)).toNat

theorem budget {r p out} (t : Trace r p) (ok : Ordered p out) (n : Nat) :
    n + 1 ≤ 2^r + misses out n := by
  obtain ⟨cap, mono⟩ := bounds t
  have track : ∀ i, i ≤ p (2*i) + misses out i := by
    intro i
    induction i with
    | zero => omega
    | succ i ih =>
      rw [misses, show 2*(i+1) = 2*i+2 by omega]
      have a := mono (2*i) (2*i+1) (by omega)
      have b := mono (2*i+1) (2*i+2) (by omega)
      have c := ok (2*i+1) (2*i+2) (by omega)
      cases h₁ : out (2*i+1) <;> cases h₂ : out (2*i+2) <;>
        simp [h₁, h₂] at c ⊢ <;> omega
  have := track n
  have h := cap (2*n)
  omega

theorem repeated {r p out} (t : Trace r p) (ok : Ordered p out) (n w : Nat) :
    w * (n + 1 - 2^r) ≤ w * misses out n :=
  Nat.mul_le_mul_left w (by have := budget t ok n; omega)

-- Last flag D. On its low side all old NOT outputs are one. The
-- old positive output at all ones dominates its original value f.
theorem mask {high last easy f old lower : Bool}
    (loc : high = false → easy = f)
    (upper : high = true → last = true ∧ old = f)
    (dominates : high = false → last = true → f = true → old = true)
    (leaves : lower = (!last && easy)) :
    (lower || (last && (high || easy) && old)) = f := by
  revert loc upper dominates leaves
  cases high <;> cases last <;> cases easy <;> cases f <;> cases old <;> cases lower <;> decide

#print axioms bounds
#print axioms budget
#print axioms repeated
#print axioms mask
end DegreeFibre
