import Std

namespace NativeMiddle

-- x and y are real matching assignments. The middle bit is either a
-- control or the capped transversal answer.
structure View (α : Type) where
  x : α
  bit : Bool
  y : α

def sign {α : Type} (g : α → Bool) (v : View α) : Bool :=
  g v.x || (v.bit && g v.y)

theorem bothCubes {α : Type} (g : α → Bool) (z y : α) (bad : g z = false) :
    (∀ x, sign g ⟨x, false, y⟩ = g x) ∧
    (∀ x, sign g ⟨z, true, x⟩ = g x) := by
  simp [sign, bad]

theorem four {α : Type} (g : α → Bool) (a b c d : α)
    (ha : g a = true) (hb : g b = false) (hc : g c = true) (hd : g d = false) :
    sign g ⟨a, false, c⟩ = true ∧ sign g ⟨b, false, c⟩ = false ∧
    sign g ⟨b, true, c⟩ = true ∧ sign g ⟨b, true, d⟩ = false := by
  simp [sign, ha, hb, hc, hd]

-- In particular the pair in the middle uses exactly the two middle
-- views that occur in the outside comparisons.
theorem shared {α : Type} (T : View α → Int) (a b c d : α)
    (step : ∀ x y, T ⟨x, false, y⟩ ≤ T ⟨x, true, y⟩) :
    T ⟨a, false, c⟩ - T ⟨b, true, d⟩ ≤
      (T ⟨a, false, c⟩ - T ⟨b, false, c⟩) +
      (T ⟨b, true, c⟩ - T ⟨b, true, d⟩) := by
  have := step b c
  omega

-- For (8) the deficiency is truncated subtraction. The last position
-- is outside the initial prefix even when all but one are already used.
theorem repair (l j : Nat) (pos : 1 ≤ j) (enough : j ≤ l) :
    j-1 < l ∧ 0-(j-1) = 0 ∧ j-(j-1) = 1 ∧ j-(j-1+1) = 0 := by
  omega

-- The optional prefix is chosen before the experiment.
theorem balance (r n start w i : Nat) (enough : n ≤ r) (fits : start ≤ r) :
    let keep := 8*r-3*n-start
    4*r ≤ keep ∧ keep ≤ 8*r ∧
    132*r+10*n+keep+(start+w+i) = 140*r+7*n+w+i := by
  dsimp
  omega

theorem switchWeight (pin a b c d inc : Nat) (first : b = a+inc)
    (second : d = c+inc) :
    pin+b+d+2 = pin+a+c+1+(2*inc+1) := by
  omega

-- A test for the single layer t-1, with arbitrary output elsewhere.
theorem clipped (w t f : Nat) (bit : f ≤ 1) (atLayer : Prop)
    (clip : w+1 = t → (atLayer ↔ f = 1)) :
    (t ≤ w ∨ (t-1 ≤ w ∧ atLayer)) ↔ t ≤ w+f := by
  by_cases atCut : w+1 = t
  · rw [clip atCut]
    omega
  · by_cases eq : atLayer <;> simp [eq] <;> omega

-- Integer tail integration for scaled atom laws. q and p are the
-- original two lists after adding the signed output bit to each weight.
def tail (xs : List Nat) (t : Nat) :=
  (xs.filter (fun x => decide (t ≤ x))).length

def mass (xs : List Nat) (u : Nat) :=
  (xs.map (fun x => min u x)).sum

theorem step (xs : List Nat) (t : Nat) :
    mass xs (t+1) = mass xs t + tail xs (t+1) := by
  induction xs with
  | nil => simp [mass, tail]
  | cons a xs ih =>
    by_cases le : t+1 ≤ a
    · simp [mass, tail, le] at ih ⊢
      omega
    · simp [mass, tail, le] at ih ⊢
      omega

theorem bounds (xs : List Nat) (u : Nat) :
    mass xs u ≤ xs.sum ∧ mass xs u ≤ u*xs.length ∧
    ((∀ x ∈ xs, x ≤ u) → mass xs u = xs.sum) ∧
    ((∀ x ∈ xs, u ≤ x) → mass xs u = u*xs.length) := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    simp only [mass, List.map_cons, List.sum_cons, List.length_cons,
      Nat.mul_succ, List.forall_mem_cons] at ih ⊢
    obtain ⟨h₁,h₂,h₃,h₄⟩ := ih
    refine ⟨by omega, by omega, ?_, ?_⟩
    · rintro ⟨ha,hxs⟩
      have := h₃ hxs
      omega
    · rintro ⟨ha,hxs⟩
      have := h₄ hxs
      omega

theorem integrated (q p : List Nat) (lo hi error : Nat)
    (len : q.length = p.length) (lower : ∀ x ∈ p, lo ≤ x)
    (upper : ∀ x ∈ q, x ≤ hi) (ord : lo ≤ hi)
    (cuts : ∀ t, lo < t → t ≤ hi → tail q t ≤ tail p t + error) :
    q.sum ≤ p.sum + (hi-lo)*error := by
  have partialSum (t : Nat) (ht : lo ≤ t) (bound : t ≤ hi) :
      mass q t ≤ mass p t + (t-lo)*error := by
    have base : mass q lo ≤ mass p lo := by
      rw [(bounds p lo).2.2.2 lower, ← len]
      exact (bounds q lo).2.1
    induction t with
    | zero =>
      have h : lo = 0 := by omega
      rw [h] at base
      omega
    | succ t ih =>
      by_cases eq : lo = t+1
      · rw [eq] at base
        omega
      have old := ih (by omega) (by omega)
      have now := cuts (t+1) (by omega) bound
      rw [step, step, show t+1-lo = (t-lo)+1 by omega, Nat.add_mul, Nat.one_mul]
      omega
  have finish := partialSum hi ord (by omega)
  rw [(bounds q hi).2.2.1 upper] at finish
  have := (bounds p hi).1
  omega

#print axioms bothCubes
#print axioms four
#print axioms shared
#print axioms repair
#print axioms balance
#print axioms switchWeight
#print axioms clipped
#print axioms integrated

end NativeMiddle
