import Std

/- The two coordinates in cell i are the progress bit and the running XOR.
   Words are extended by zero outside the finite vertex. A fixed point of
   P ∘ S has this padding automatically. -/
namespace MergedPrefix

abbrev Cell := Bool × Bool
abbrev Word := Nat → Cell
abbrev Input := Nat → Bool
def off : Cell := (false, false)
def start : Cell := (true, false)

def parity (a : Input) : Nat → Bool
  | 0 => false
  | i+1 => xor (parity a i) (a i)

def stage (a : Input) (k : Nat) : Word :=
  fun i => if i < k then (true, parity a (i+1)) else off

def previous (u : Word) : Nat → Cell
  | 0 => start
  | i+1 => u i

def step (b : Bool) (c : Cell) : Cell :=
  (c.1, c.1 && xor c.2 b)

def S (n : Nat) (a : Input) (u : Word) : Word :=
  fun i => if i < n then step (a i) (previous u i) else off

def P (v : Word) : Word :=
  fun i => if (v (i+1)).1 then v i else off

theorem advance (a : Input) {k n : Nat} (hk : k < n) :
    S n a (stage a k) = stage a (k+1) := by
  funext i
  cases i with
  | zero =>
    simp [S, stage, show 0 < n by omega, previous, start, step, parity]
  | succ i =>
    by_cases hi : i < k
    · simp [S, previous, stage, hi, show i+1 < n by omega, step, parity]
    · simp [S, previous, stage, hi, step, off]

theorem retreat (a : Input) (k : Nat) :
    P (stage a (k+1)) = stage a k := by
  funext i
  by_cases hi : i < k
  · simp [P, stage, hi, show i < k+1 by omega]
  · simp [P, stage, hi, off]

theorem source (n : Nat) (a : Input) (hn : 0 < n) :
    P (stage a 0) = stage a 0 ∧ S n a (stage a 0) ≠ stage a 0 ∧
    P (S n a (stage a 0)) = stage a 0 := by
  rw [advance a hn, retreat]
  refine ⟨?_, ?_, rfl⟩
  · funext i
    simp [P, stage, off]
  · intro h
    have := congrFun h 0
    simp [stage, off] at this

theorem firstOff (u : Word) (j : Nat) (h : (u j).1 = false) :
    ∃ k ≤ j, (u k).1 = false ∧ ∀ i < k, (u i).1 = true := by
  induction j using Nat.strongRecOn with
  | ind j ih =>
    by_cases he : ∃ i < j, (u i).1 = false
    · obtain ⟨i, hi, ho⟩ := he
      obtain ⟨k, hk, h1, h2⟩ := ih i hi ho
      exact ⟨k, by omega, h1, h2⟩
    · refine ⟨j, Nat.le_refl j, h, fun i hi => ?_⟩
      cases hv : (u i).1 with
      | false => exact False.elim (he ⟨i, hi, hv⟩)
      | true => rfl

theorem fixed {n : Nat} (hn : 0 < n) (a : Input) (u : Word)
    (h : P (S n a u) = u) : ∃ k < n, u = stage a k := by
  have recEq (i : Nat) : u i =
      if i+1 < n ∧ (u i).1 = true then step (a i) (previous u i) else off := by
    have hi := congrFun h.symm i
    by_cases hl : i+1 < n
    · simpa [P, S, hl, show i < n by omega, step, previous] using hi
    · simpa [P, S, hl, off] using hi
  have last : u (n-1) = off := by
    simpa [show ¬ (n-1+1 < n) by omega] using recEq (n-1)
  obtain ⟨k,hk,ho,ha⟩ := firstOff u (n-1) (by rw [last]; rfl)
  have down (i : Nat) (hi : k ≤ i) : u i = off := by
    induction i with
    | zero =>
      have hz : (u 0).1 = false := by simpa [show k = 0 by omega] using ho
      simpa [hz] using recEq 0
    | succ i ih =>
      by_cases he : i+1 = k
      · subst k
        simpa [ho] using recEq (i+1)
      · have hprev := ih (by omega)
        simpa [previous, hprev, step, off] using recEq (i+1)
  refine ⟨k, by omega, ?_⟩
  funext i
  by_cases hi : i < k
  · rw [stage, if_pos hi]
    induction i with
    | zero =>
      simpa [ha 0 hi, show 0+1 < n by omega, previous, step, start, parity]
        using recEq 0
    | succ i ih =>
      have hprev := ih (by omega)
      simpa [ha (i+1) hi, show i+1+1 < n by omega, previous, step, hprev, parity]
        using recEq (i+1)
  · simpa [stage, hi] using down i (by omega)

theorem edges {n : Nat} (hn : 0 < n) (a : Input) (u v : Word) :
    (S n a u = v ∧ P v = u) ↔
      ∃ k < n, u = stage a k ∧ v = stage a (k+1) := by
  constructor
  · rintro ⟨rfl, h⟩
    obtain ⟨k,hk,rfl⟩ := fixed hn a u h
    exact ⟨k, hk, rfl, advance a hk⟩
  · rintro ⟨k,hk,rfl,rfl⟩
    exact ⟨advance a hk, retreat a k⟩

theorem colour (a : Input) (n : Nat) :
    (stage a (n+1) n).2 = parity a (n+1) := by
  simp [stage]

#print axioms source
#print axioms edges
#print axioms colour
end MergedPrefix
