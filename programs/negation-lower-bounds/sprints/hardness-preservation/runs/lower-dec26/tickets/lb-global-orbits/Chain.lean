import Std

namespace OrbitChain

-- On a fixed layer indexed by alternating score, all direct inputs
-- are nondecreasing. Record the numerical NOT input prefix on it.
def Ordered (p : Nat → Nat) (b : Nat → Bool) : Prop :=
  ∀ i j, i ≤ j → p i = p j → (b i).toNat ≤ (b j).toNat

inductive Prefix : Nat → (Nat → Nat) → Prop
  | empty : Prefix 0 (fun _ => 0)
  | step {d : Nat} {p : Nat → Nat} (prev : Prefix d p)
      {b : Nat → Bool} (valid : Ordered p b) :
      Prefix (d+1) (fun i => 2 * p i + (b i).toNat)

theorem prefixFacts {d} {p : Nat → Nat} (pre : Prefix d p) :
    (∀ i, p i < 2^d) ∧ (∀ i j, i ≤ j → p i ≤ p j) := by
  induction pre with
  | empty => simp
  | @step d p _ b valid ih =>
    constructor
    · intro i
      have := ih.1 i
      change 2 * p i + (b i).toNat < 2^(d+1)
      rw [Nat.pow_succ]
      cases b i <;> simp <;> omega
    · intro i j ij
      change 2 * p i + (b i).toNat ≤ 2 * p j + (b j).toNat
      have h := ih.2 i j ij
      by_cases eq : p i = p j
      · have := valid i j ij eq
        omega
      · cases b i <;> cases b j <;> simp <;> omega

theorem alternating {d n} {p : Nat → Nat} {out : Nat → Bool}
    (pre : Prefix d p) (valid : Ordered p out)
    (drops : ∀ i, i < n → out (2*i+1) = true ∧ out (2*(i+1)) = false) :
    n < 2^d := by
  obtain ⟨bound, mono⟩ := prefixFacts pre
  suffices h : ∀ r, r ≤ n → r ≤ p (2*r) by
    exact Nat.lt_of_le_of_lt (h n (Nat.le_refl _)) (bound _)
  intro r
  induction r with
  | zero => exact fun _ => Nat.zero_le _
  | succ r ih =>
    intro le
    have hr := ih (by omega)
    have ha := mono (2*r) (2*r+1) (by omega)
    have hb := mono (2*r+1) (2*(r+1)) (by omega)
    have ne : p (2*r+1) ≠ p (2*(r+1)) := by
      intro eq
      have h := valid _ _ (by omega) eq
      obtain ⟨yes, no⟩ := drops r le
      simp [yes, no] at h
    omega

def cut (l j r d : Nat) (high easy f : Bool) : Prop :=
  if d ≤ 2*l then high = true ∨ d ≤ 2*j + easy.toNat
  else if d = 2*l+1 then
    (1 ≤ 2*r + f.toNat) ∧ (high = true ∨ (l ≤ j ∧ easy = true))
  else high = true ∧ d - 2*l ≤ 2*r + f.toNat

theorem splice {l j r d : Nat} {high easy f : Bool} (small : j ≤ l)
    (localOK : high = false → easy = f) :
    cut l j r d high easy f ↔
      d ≤ 2*(if high then l + r else j) + f.toNat := by
  unfold cut
  cases high <;> cases easy <;> cases f <;> simp_all <;> first | omega | split <;> omega

#print axioms prefixFacts
#print axioms alternating
#print axioms splice
end OrbitChain
