import Std.Tactic

/-!
The loss estimate in linear.md. Heights of all dropped long slots are
grouped by code length L and band v = floor((k-z)/B). The minimum
changed height is z. Only the grouping conditions are assumed here.
-/

namespace SetupWeighted

theorem space (h : Nat) (lo : 4 ≤ h) : h - 1 ≤ 2^(h - h/2) := by
  induction h using Nat.strongRecOn with
  | ind h ih =>
    by_cases small : h < 6
    · have eq : h = 4 ∨ h = 5 := by omega
      rcases eq with rfl | rfl <;> decide
    have prev := ih (h-2) (by omega) (by omega)
    rw [show h-h/2 = ((h-2)-(h-2)/2)+1 by omega, Nat.pow_succ]
    omega

theorem offset {h L k i : Nat} (lo : 2 ≤ L) (len : 2*L ≤ h)
    (delay : k + L ≤ h) (id : i < 2^(L-1)) :
    k * 2^(h/2) + i < 2^h := by
  have rem := Nat.lt_of_lt_of_le id
    (Nat.pow_le_pow_right (by decide) (show L-1 ≤ h/2 by omega))
  have room : k+1 ≤ 2^(h-h/2) := Nat.le_trans (by omega) (space h (by omega))
  have ok := Nat.mul_le_mul_right (2^(h/2)) room
  rw [Nat.add_mul, Nat.one_mul, ← Nat.pow_add, show h-h/2+h/2 = h by omega] at ok
  omega

def W (K B h : Nat) := 2 ^ ((K-h)/B)

theorem ratio {K B h z L v : Nat} (pos : 0 < B) (cap : h ≤ K)
    (delay : z + (2*L+v)*B ≤ h) :
    W K B h * 2^(2*L+v) ≤ W K B z := by
  have exp : (K-h)/B + (2*L+v) ≤ (K-z)/B := by
    apply (Nat.le_div_iff_mul_le pos).mpr
    rw [Nat.add_mul]
    have := Nat.div_mul_le_self (K-h) B
    omega
  unfold W
  rw [← Nat.pow_add]
  exact Nat.pow_le_pow_right (by decide) exp

def mass (K B : Nat) (xs : List Nat) := (xs.map (W K B)).sum

theorem batch {K B z L v : Nat} (pos : 0 < B) (xs : List Nat)
    (valid : ∀ h ∈ xs, h ≤ K ∧ z + (2*L+v)*B ≤ h) :
    mass K B xs * 2^(2*L+v) ≤ xs.length * W K B z := by
  induction xs with
  | nil => simp [mass]
  | cons h hs ih =>
    have good := valid h (by simp)
    have one := ratio pos good.1 good.2
    have rest := ih (fun x hx => valid x (by simp [hx]))
    change (W K B h + mass K B hs) * _ ≤ (hs.length+1)*_
    rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
    omega

theorem band {K B z L v : Nat} (pos : 0 < B) (xs : List Nat)
    (valid : ∀ h ∈ xs, h ≤ K ∧ z + (2*L+v)*B ≤ h)
    (size : xs.length ≤ B*2^L) :
    mass K B xs * 2^(L+v) ≤ B * W K B z := by
  have bound := Nat.le_trans (batch pos xs valid) (Nat.mul_le_mul_right _ size)
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos L)
  rw [Nat.mul_assoc, ← Nat.pow_add, show L+v+L = 2*L+v by omega]
  rw [Nat.mul_right_comm B (W K B z) (2^L)]
  exact bound

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => f 0 + total (fun i => f (i+1)) n

theorem geometric (n m A : Nat) (f : Nat → Nat)
    (decay : ∀ i, i < n → f i * 2^(m+i) ≤ A) :
    total f n * 2^m ≤ 2*A := by
  induction n generalizing m f with
  | zero => simp [total]
  | succ n ih =>
    have hd := decay 0 (by omega)
    rw [Nat.add_zero] at hd
    have tail := ih (m+1) (fun i => f (i+1)) (by
      intro i small
      rw [show m+1+i = m+(i+1) by omega]
      exact decay (i+1) (by omega))
    rw [Nat.pow_succ, ← Nat.mul_assoc] at tail
    rw [total, Nat.add_mul]
    omega

/-- Row i has parameter L0+i and column v groups a block of B horizons.
No nonemptiness or independence of the groups is needed. -/
structure Grid (K B z L0 : Nat) where
  rows : Nat
  cols : Nat
  slots : Nat → Nat → List Nat
  size : ∀ i < rows, ∀ v < cols, (slots i v).length ≤ B * 2^(L0+i)
  valid : ∀ i < rows, ∀ v < cols, ∀ h ∈ slots i v,
    h ≤ K ∧ z + (2*(L0+i)+v)*B ≤ h

variable {K B z L0 : Nat}

def row (G : Grid K B z L0) (i : Nat) : Nat :=
  total (fun v => mass K B (G.slots i v)) G.cols

def loss (G : Grid K B z L0) : Nat := total (row G) G.rows

theorem half (G : Grid K B z L0) (pos : 0 < B) (cut : 8*B ≤ 2^L0) :
    2 * loss G ≤ W K B z := by
  have inner : ∀ i, i < G.rows → row G i * 2^(L0+i) ≤ 2*(B*W K B z) := by
    intro i hi
    apply geometric
    exact fun v hv => band pos _ (G.valid i hi v hv) (G.size i hi v hv)
  have outer := geometric G.rows L0 _ (row G) inner
  have bound : loss G * (8*B) ≤ 2*(2*(B*W K B z)) :=
    Nat.le_trans (Nat.mul_le_mul_left (loss G) cut) outer
  apply Nat.le_of_mul_le_mul_right (c := 4*B) _ (by omega)
  calc
    2 * loss G * (4*B) = loss G * (8*B) := by
      rw [show (8:Nat) = 2*4 by decide]
      ac_rfl
    _ ≤ _ := bound
    _ = W K B z * (4*B) := by
      rw [show (4:Nat) = 2*2 by decide]
      ac_rfl

/-- After common true contributions are canceled, at least one rising slot
has height z. The grid contains all losses, possibly with extra slots. -/
theorem advance (G : Grid K B z L0) (pos : 0 < B) (cut : 8*B ≤ 2^L0)
    {before after : Nat} (gain : before + W K B z ≤ after + loss G) :
    before < after := by
  have := half G pos cut
  have nz : 0 < W K B z := Nat.two_pow_pos _
  omega

end SetupWeighted

#print axioms SetupWeighted.offset
#print axioms SetupWeighted.ratio
#print axioms SetupWeighted.band
#print axioms SetupWeighted.half
#print axioms SetupWeighted.advance
