import Std

namespace BandLocal

/-- Test k votes of ell weights each. L is the first promised total weight,
    w the sum of data weights, i the number of extra enables. -/
theorem window {k ell a L d w i : Nat} (h : k * ell ≤ d)
    (pos : 1 ≤ ell) (base : k * a ≤ L)
    (lo : k * a ≤ w) (hi : w ≤ k * (a + (ell - 1))) (index : i < k) :
    L ≤ L - k * a + w + i ∧ L - k * a + w + i < L + d := by
  rw [Nat.mul_add, Nat.mul_sub, Nat.mul_one] at hi
  have h' : k ≤ k * ell := Nat.le_mul_of_pos_right _ pos
  omega

/-- With row r and column c fixed by the enabled slot, the local records
    can use any subword of the slot. g is increasing. -/
theorem slot {A B J : Type} (data : A → B → J → Prop) (on : A → B → Prop)
    (g : (J → Prop) → Prop)
    (mono : ∀ x y, (∀ j, x j → y j) → g x → g y) :
    (∃ r c y, on r c ∧ (∀ j, y j → data r c j) ∧ g y) ↔
    ∃ r c, on r c ∧ g (data r c) := by
  constructor
  · rintro ⟨r, c, y, h, sub, hy⟩
    exact ⟨r, c, h, mono y _ sub hy⟩
  · rintro ⟨r, c, h, hy⟩
    exact ⟨r, c, data r c, h, fun _ hj => hj, hy⟩

/-- At stage i only the current ballot can be both enabled and true. -/
theorem pivot (g : Nat → Prop) (i : Nat) (past : ∀ j, j < i → ¬ g j) :
    (∃ j, j ≤ i ∧ g j) ↔ g i := by
  constructor
  · rintro ⟨j, bound, h⟩
    have : j = i := by
      have h' : ¬ j < i := fun hj => past j hj h
      omega
    exact this ▸ h
  · exact fun h => ⟨i, Nat.le_refl _, h⟩

def odd (r b a : Nat) := if 2*a + 1 ≤ 2*r + b then 1 else 0

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

theorem oddSum (k r b : Nat) (hb : b ≤ 1) :
    total (odd r b) k = min k (r+b) := by
  induction k with
  | zero => simp [total]
  | succ k ih =>
    rw [total, ih]
    unfold odd
    split <;> omega

/-- The rank at no i is at most that at yes i+1. No order between
    the two pivot words of any single stage is required. -/
theorem budget (u v : Nat → Nat) (l k : Nat)
    (top : ∀ i, i < l → u i < k ∧ v i < k)
    (bridge : ∀ i, i+1 < l → v i ≤ u (i+1)) (hl : 0 < l) :
    total (fun i => total (odd (v i) 0) k) l + l ≤
      total (fun i => total (odd (u i) 1) k) l + v (l-1) := by
  induction l with
  | zero => omega
  | succ l ih =>
    rw [total, total,
        oddSum _ _ _ (by decide), oddSum _ _ _ (by decide)]
    have ⟨hu, hv⟩ := top l (by omega)
    cases l with
    | zero => simp only [total, Nat.add_sub_cancel]; omega
    | succ j =>
      have prev := ih (fun i h => top i (by omega)) (fun i h => bridge i (by omega))
        (by omega)
      have rising := bridge j (by omega)
      simp only [Nat.add_sub_cancel] at prev ⊢
      omega

theorem surplus (u v : Nat → Nat) (k : Nat)
    (top : ∀ i, i < k → u i < k ∧ v i < k)
    (bridge : ∀ i, i+1 < k → v i ≤ u (i+1)) (hk : 0 < k) :
    total (fun i => total (odd (v i) 0) k) k <
      total (fun i => total (odd (u i) 1) k) k := by
  have h := budget u v k k top bridge hk
  have last := (top (k-1) (by omega)).2
  omega

#print axioms window
#print axioms slot
#print axioms pivot
#print axioms oddSum
#print axioms surplus

end BandLocal
