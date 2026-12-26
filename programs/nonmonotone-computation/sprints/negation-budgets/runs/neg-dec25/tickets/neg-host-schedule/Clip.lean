import CslibFrontier.Foundations.Data.BitString.Weight

/-!
Regular version of the pseudo-complement recursion in Kardeş, Lemma 5.1.
Use exactly the same signed evaluator in every internal node, all M children,
and allow repeated erasures. No variable ordering or simplified subcircuit
is selected by the generator.
-/

namespace PrescribedClip
open Cslib Cslib.BitString
variable {M : ℕ}

def cut (a w : ℕ) : Bool := decide (a ≤ w)

/-- Lower endpoint a, number of weights d. At d=0 this is just a threshold. -/
def band (f : BitString M → Bool) (a d : ℕ) (x : BitString M) : Bool :=
  cut (a+d) (weight x) || (cut a (weight x) && f x)

def tree (P : BitString M → BitString M → Bool) (a : ℕ) :
    ℕ → BitString M → Bool
  | 0, x => cut a (weight x)
  | d+1, x =>
    let h := fun i => tree P a d (Function.update x i false)
    cut (a+(d+1)) (weight x) || (cut a (weight x) && P x h)

theorem correct {P : BitString M → BitString M → Bool} {f : BitString M → Bool}
    (mono : Monotone f) (pos : ∀ x, Monotone (P x))
    (signs : ∀ x, P x (fun i => !(x i)) = f x)
    (a d) (x : BitString M) : tree P a d x = band f a d x := by
  induction d generalizing x with
  | zero =>
    change cut a _ = (cut a _ || (cut a _ && f x))
    cases cut a (weight x) <;> rfl
  | succ d ih =>
    rw [tree]
    by_cases high : a+(d+1) ≤ weight x
    · simp [band, cut, high]
    by_cases low : a ≤ weight x
    · let h (i : Fin M) := tree P a d (Function.update x i false)
      have matchAt : P x h = f x := by
        cases bits : f x with
        | true =>
          have comp : (fun j => !(x j)) ≤ h := by
            intro i
            dsimp only
            cases val : x i with
            | true => exact Bool.false_le _
            | false =>
              have eq : Function.update x i false = x := by
                rw [← val]
                exact Function.update_eq_self i x
              unfold h
              rw [eq, ih]
              simp [band, cut, low, bits]
          have rise := pos x comp
          rw [signs, bits] at rise
          exact le_antisymm (Bool.le_true _) rise
        | false =>
          have comp : h ≤ (fun j => !(x j)) := by
            intro i
            dsimp only
            cases val : x i with
            | false => exact Bool.le_true _
            | true =>
              have down : Function.update x i false ≤ x := by
                intro j
                by_cases eq : j = i <;> simp [eq]
              have val' : f (Function.update x i false) = false :=
                le_antisymm ((mono down).trans_eq bits) (Bool.false_le _)
              have drop := weight_update_false val
              have short : ¬ a+d ≤ weight (Function.update x i false) := by omega
              unfold h
              rw [ih]
              simp [band, cut, short, val']
          have fall := pos x comp
          rw [signs, bits] at fall
          exact le_antisymm fall (Bool.false_le _)
      unfold h at matchAt
      simp only [band, matchAt]
    · simp [band, cut, low]

theorem selected {P : BitString M → BitString M → Bool} {f : BitString M → Bool}
    (mono : Monotone f) (pos : ∀ x, Monotone (P x))
    (signs : ∀ x, P x (fun i => !(x i)) = f x)
    (D : ℕ) (nonzero : 0 < D) (x : BitString M) :
    tree P (weight x / D * D) D x = f x := by
  rw [correct mono pos signs]
  have above := Nat.div_mul_le_self (weight x) D
  have below : ¬ weight x / D * D + D ≤ weight x := by
    have h := Nat.mod_add_div (weight x) D
    rw [Nat.mul_comm D] at h
    have := Nat.mod_lt (weight x) nonzero
    omega
  simp [band, cut, above, below]

#print axioms selected
end PrescribedClip

namespace PrescribedClip

/-- One common comparison result from all the active-prefix candidates. -/
def upper (w n delta : ℕ) (active : ℕ → Bool) : Bool :=
  (List.range n).any fun j => active j && decide ((2*j+1)*delta ≤ w)

/-- The complement in this definition is shared across the entire round. -/
def branch (active : ℕ → Bool) (bit : Bool) (k : ℕ) :=
  active (k/2) && (if k%2 = 0 then !bit else bit)

def locate (w D : ℕ) : ℕ → ℕ → (ℕ → Bool) → (ℕ → Bool)
  | 0, _, active => active
  | r+1, n, active =>
    let bit := upper w n (2^r*D) active
    locate w D r (2*n) (branch active bit)

private theorem branch_exact {a : ℕ → Bool} {i : ℕ}
    (unique : ∀ j, a j = true ↔ j = i) (b : Bool) :
    ∀ k, branch a b k = true ↔ k = 2*i + b.toNat := by
  intro k
  cases b <;> simp [branch, unique] <;> omega

private theorem search (w D r n : ℕ) (hd : 0 < D) (active : ℕ → Bool) (i : ℕ)
    (hi : i < n) (unique : ∀ j, active j = true ↔ j = i)
    (left : i*(2^r*D) ≤ w) (right : w < (i+1)*(2^r*D)) :
    ∀ k, locate w D r n active k = true ↔ k = w/D := by
  induction r generalizing n active i with
  | zero =>
    simp only [pow_zero, one_mul] at left right
    have low := (Nat.le_div_iff_mul_le hd).2 left
    have high := (Nat.div_lt_iff_lt_mul hd).2 right
    have eq : w/D = i := by omega
    rw [eq]
    exact unique
  | succ r ih =>
    let delta := 2^r*D
    let bit := upper w n delta active
    have spec : bit = true ↔ (2*i+1)*delta ≤ w := by
      simp only [bit, upper, List.any_eq_true, List.mem_range, Bool.and_eq_true, unique,
        decide_eq_true_eq]
      exact ⟨fun ⟨j, _, h, bound⟩ => h ▸ bound, fun h => ⟨i, hi, rfl, h⟩⟩
    rw [show 2^(r+1)*D = 2*delta by unfold delta; rw [pow_succ', Nat.mul_assoc]] at left right
    simp only [Nat.add_mul, Nat.one_mul, ← Nat.mul_assoc] at left right
    rw [locate]
    apply ih (2*n) (branch active bit) (2*i+bit.toNat) _ (branch_exact unique bit)
    · change (2*i+bit.toNat)*delta ≤ w
      cases he : bit
      · simp only [Bool.toNat_false, add_zero]
        rwa [Nat.mul_comm 2 i]
      · exact spec.mp he
    · change w < (2*i+bit.toNat+1)*delta
      cases he : bit
      · have h := mt spec.mpr (by simp [he] : bit ≠ true)
        simpa using Nat.lt_of_not_ge h
      · simp only [Bool.toNat_true, Nat.add_mul, Nat.one_mul, Nat.mul_comm 2 i]
        omega
    · cases bit <;> simp <;> omega

/-- A single selected interval after exactly q rounds. -/
theorem address {w D q : ℕ} (hd : 0 < D) (fits : w < 2^q*D) :
    w/D < 2^q ∧
    ∀ k, locate w D q 1 (fun i => decide (i=0)) k = true ↔ k = w/D := by
  exact ⟨(Nat.div_lt_iff_lt_mul hd).2 fits, search _ _ _ _ hd _ 0 (by decide)
    (by simp) (by simp) (by simpa using fits)⟩

#print axioms address
end PrescribedClip
