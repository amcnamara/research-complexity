import Std

/- Low bits of an address select a previously initialized cell.
   For the application, n = m + 1 + 2*b with m = 2^d, and c is parity
   of the d-bit address. Indices here start at zero. -/
namespace MergedWiring

structure Cell where
  p : Bool
  z : Bool
  t : Bool

abbrev Word := Nat → Cell
def off : Cell := ⟨false, false, false⟩
def reset : Cell := ⟨true, false, false⟩

def prev (u : Word) : Nat → Cell
  | 0 => reset
  | i+1 => u i

def row (m : Nat) (c : Nat → Bool) (a : Nat → Nat) (u : Word) (i : Nat) : Cell :=
  let v := prev u i
  if i < m then ⟨v.p, v.p && c i, false⟩
  else if i = m then ⟨v.p, false, false⟩
  else
    let j := (i - (m+1)) / 2
    if i = m+1+2*j then ⟨v.p, v.z, v.p && (u (a j)).z⟩
    else ⟨v.p, xor v.z v.t, false⟩

def S (n m : Nat) (c : Nat → Bool) (a : Nat → Nat) (u : Word) : Word :=
  fun i => if i < n then row m c a u i else off

def P (v : Word) : Word :=
  fun i => if (v (i+1)).p then v i else off

def running (c : Nat → Bool) (a : Nat → Nat) : Nat → Bool
  | 0 => false
  | j+1 => xor (running c a j) (c (a j))

def full (m : Nat) (c : Nat → Bool) (a : Nat → Nat) : Word := fun i =>
  if i < m then ⟨true, c i, false⟩
  else if i = m then reset
  else
    let j := (i - (m+1)) / 2
    if i = m+1+2*j then ⟨true, running c a j, c (a j)⟩
    else ⟨true, running c a (j+1), false⟩

def stage (m : Nat) (c : Nat → Bool) (a : Nat → Nat) (k : Nat) : Word :=
  fun i => if i < k then full m c a i else off

variable (m : Nat) (c : Nat → Bool) (a : Nat → Nat)

theorem progress (u : Word) (i : Nat) : (row m c a u i).p = (prev u i).p := by
  unfold row
  dsimp
  split <;> first | rfl | split <;> first | rfl | split <;> rfl

theorem silent (u : Word) (i : Nat) (h : prev u i = off) : row m c a u i = off := by
  simp [row, h, off]

theorem full_on (i : Nat) : (full m c a i).p = true := by
  simp [full, reset]
  split <;> first | rfl | split <;> first | rfl | split <;> rfl

theorem reset_cell : full m c a m = reset := by simp [full]

theorem read_cell (j : Nat) :
    full m c a (m+1+2*j) = ⟨true, running c a j, c (a j)⟩ := by
  simp [full, show ¬ m+1+2*j < m by omega, show m+1+2*j ≠ m by omega,
    show (m+1+2*j-(m+1))/2 = j by omega]

theorem add_cell (j : Nat) :
    full m c a (m+1+2*j+1) = ⟨true, running c a (j+1), false⟩ := by
  simp [full, show ¬ m+1+2*j+1 < m by omega, show m+1+2*j+1 ≠ m by omega,
    show (m+1+2*j-m)/2 = j by omega]

theorem preceding (j : Nat) : full m c a (m+2*j) = ⟨true, running c a j, false⟩ := by
  cases j with
  | zero => simp [reset_cell, reset, running]
  | succ j =>
    rw [show m+2*(j+1)=m+1+2*j+1 by omega, add_cell]

theorem compute (ha : ∀ j, a j < m) (i : Nat) (u : Word)
    (hu : ∀ l < i, u l = full m c a l) :
    row m c a u i = full m c a i := by
  have hp : (prev u i).p = true := by
    cases i with
    | zero => rfl
    | succ i => simp [prev, hu i (by omega), full_on]
  by_cases hl : i < m
  · simp [row, full, hl, hp]
  by_cases he : i = m
  · subst i
    simp [row, hp, reset_cell, reset]
  obtain ⟨j,hj⟩ : ∃ j, i = m+1+2*j ∨ i = m+1+2*j+1 :=
    ⟨(i-(m+1))/2, by omega⟩
  rcases hj with hj | hj
  · subst i
    have hprev : prev u (m+1+2*j) = ⟨true, running c a j, false⟩ := by
      rw [show m+1+2*j=m+2*j+1 by omega, prev, hu _ (by omega), preceding]
    have hread : u (a j) = ⟨true, c (a j), false⟩ := by
      rw [hu _ (by have := ha j; omega)]
      simp [full, ha j]
    rw [read_cell]
    simp [row, hprev, hl, he, show (m+1+2*j-(m+1))/2=j by omega, hread]
  · subst i
    rw [add_cell]
    simp [row, prev, hl, he, hu (m+1+2*j) (by omega), read_cell, running,
      show (m+1+2*j-m)/2=j by omega]

variable {n : Nat}

theorem advance (ha : ∀ j, a j < m) {k : Nat} (hk : k < n) :
    S n m c a (stage m c a k) = stage m c a (k+1) := by
  funext i
  by_cases hi : i < k+1
  · rw [S, if_pos (show i < n by omega), compute m c a ha i _ (by
      intro l hl
      simp [stage, show l < k by omega])]
    simp [stage, hi]
  · have hprev : prev (stage m c a k) i = off := by
      cases i with
      | zero => omega
      | succ i => simp [prev, stage, show ¬ i < k by omega]
    have hz := silent m c a _ i hprev
    unfold S
    rw [hz]
    simp [stage, hi]

theorem retreat (k : Nat) : P (stage m c a (k+1)) = stage m c a k := by
  funext i
  by_cases hi : i < k
  · simp [P, stage, hi, show i < k+1 by omega, full_on]
  · simp [P, stage, hi, off]

theorem firstOff (u : Word) (j : Nat) (h : (u j).p = false) :
    ∃ k ≤ j, (u k).p = false ∧ ∀ i < k, (u i).p = true := by
  induction j using Nat.strongRecOn with
  | ind j ih =>
    by_cases he : ∃ i < j, (u i).p = false
    · obtain ⟨i, hi, ho⟩ := he
      obtain ⟨k, hk, h1, h2⟩ := ih i hi ho
      exact ⟨k, by omega, h1, h2⟩
    · refine ⟨j, Nat.le_refl j, h, fun i hi => ?_⟩
      cases hv : (u i).p with
      | false => exact False.elim (he ⟨i, hi, hv⟩)
      | true => rfl

theorem fixed (ha : ∀ j, a j < m) (hn : 0 < n) (u : Word)
    (h : P (S n m c a u) = u) : ∃ k < n, u = stage m c a k := by
  have recEq (i : Nat) : u i =
      if i+1 < n ∧ (u i).p = true then row m c a u i else off := by
    have hi := congrFun h.symm i
    by_cases hl : i+1 < n
    · simpa [P, S, hl, show i < n by omega, progress, prev] using hi
    · simpa [P, S, hl, off] using hi
  have last : u (n-1) = off := by
    simpa [show ¬ (n-1+1 < n) by omega] using recEq (n-1)
  obtain ⟨k,hk,ho,ha'⟩ := firstOff u (n-1) (by rw [last]; rfl)
  refine ⟨k, by omega, ?_⟩
  funext i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    by_cases hi : i < k
    · have earlier (l : Nat) (hl : l < i) : u l = full m c a l := by
        simpa [stage, show l < k by omega] using ih l hl
      simpa [ha' i hi, hi, stage, compute m c a ha i u earlier, show i+1 < n by omega]
        using recEq i
    · by_cases he : i = k
      · subst i
        simpa [ho, stage] using recEq k
      · have hprev : prev u i = off := by
          cases i with
          | zero => omega
          | succ i => simpa [stage, prev, show ¬ i < k by omega] using ih i (by omega)
        simpa [stage, hi, silent m c a _ i hprev] using recEq i

theorem edges (ha : ∀ j, a j < m) (hn : 0 < n) (u v : Word) :
    (S n m c a u = v ∧ P v = u) ↔
      ∃ k < n, u = stage m c a k ∧ v = stage m c a (k+1) := by
  constructor
  · rintro ⟨rfl, h⟩
    obtain ⟨k,hk,rfl⟩ := fixed m c a ha hn u h
    exact ⟨k, hk, rfl, advance m c a ha hk⟩
  · rintro ⟨k,hk,rfl,rfl⟩
    exact ⟨advance m c a ha hk, retreat m c a k⟩

theorem colour (b : Nat) :
    (stage m c a (m+1+2*b) (m+2*b)).z = running c a b := by
  simp [stage, preceding, show m+2*b < m+1+2*b by omega]

#print axioms edges
#print axioms colour
end MergedWiring
