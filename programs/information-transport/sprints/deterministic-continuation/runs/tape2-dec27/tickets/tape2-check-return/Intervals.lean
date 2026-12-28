import Std

/- Cover an arbitrary high-address range by peeling both ends and
halving. Then search an implicit prefix with a dyadic witness procedure. -/
namespace ReturnCheck

structure Tile where
  a : Nat
  j : Nat

def inside (x : Nat) (t : Tile) := x / 2^t.j = t.a
def expand (t : Tile) : Tile := ⟨t.a, t.j + 1⟩
def endTile (x : Nat) : List Tile := if x % 2 = 1 then [⟨x, 0⟩] else []
def rightTile (y : Nat) : List Tile := if y % 2 = 1 then [⟨y-1, 0⟩] else []

def cover : Nat → Nat → Nat → List Tile
  | 0, lo, hi => if lo < hi then [⟨lo, 0⟩] else []
  | n+1, lo, hi => if lo < hi then
      endTile lo ++ (cover n ((lo+1)/2) (hi/2)).map expand ++ rightTile hi
    else []

theorem price (n lo hi : Nat) : (cover n lo hi).length ≤ 2*n+1 := by
  induction n generalizing lo hi with
  | zero => simp [cover]; split <;> simp
  | succ n ih =>
    have bound := ih ((lo+1)/2) (hi/2)
    rw [cover]
    split
    · simp only [List.length_append, List.length_map, endTile, rightTile]
      split <;> split <;> simp only [List.length_nil, List.length_cons] <;> omega
    · simp

theorem expand_iff (x : Nat) (t : Tile) : inside x (expand t) ↔ inside (x/2) t := by
  simp only [inside, expand, Nat.div_div_eq_div_mul, Nat.pow_succ, Nat.mul_comm 2]

theorem exact_cover (n lo hi x : Nat) (size : hi ≤ 2^n) :
    (∃ t ∈ cover n lo hi, inside x t) ↔ lo ≤ x ∧ x < hi := by
  induction n generalizing lo hi x with
  | zero =>
    rw [cover]
    simp only [Nat.pow_zero] at size
    split <;> simp [inside] <;> omega
  | succ n ih =>
    rw [Nat.pow_succ] at size
    have mid := ih ((lo+1)/2) (hi/2) (x/2) (by omega)
    have left : (∃ t ∈ endTile lo, inside x t) ↔ lo % 2 = 1 ∧ x = lo := by
      unfold endTile
      split <;> simp_all [inside]
    have right : (∃ t ∈ rightTile hi, inside x t) ↔ hi % 2 = 1 ∧ x = hi-1 := by
      unfold rightTile
      split <;> simp_all [inside]
    have middle :
        (∃ t ∈ (cover n ((lo+1)/2) (hi/2)).map expand, inside x t) ↔
        (lo+1)/2 ≤ x/2 ∧ x/2 < hi/2 := by
      rw [← mid]
      simp only [List.mem_map, expand_iff]
      constructor
      · rintro ⟨_, ⟨t, ht, rfl⟩, h⟩
        exact ⟨t, ht, (expand_iff x t).mp h⟩
      · rintro ⟨t, ht, h⟩
        exact ⟨expand t, ⟨t, ht, rfl⟩, (expand_iff x t).mpr h⟩
    rw [cover]
    split
    · simp only [List.mem_append, or_and_right, exists_or, left, middle, right]
      omega
    · simp; omega

def answers (P : Nat → Prop) : Option Nat → Prop
  | none => ∀ x, ¬ P x
  | some x => P x

def firstHit (test : Tile → Option Nat) : List Tile → Option Nat
  | [] => none
  | t :: rest =>
    match test t with
    | none => firstHit test rest
    | some x => some x

/-- Test may enforce several coordinate equalities. Its witness must be
an actual address, since the algorithm needs to mark the offending block. -/
theorem correct_list (P : Nat → Prop) (test : Tile → Option Nat)
    (ok : ∀ t, answers (fun x => inside x t ∧ P x) (test t)) (ts : List Tile) :
    answers (fun x => (∃ t ∈ ts, inside x t) ∧ P x) (firstHit test ts) := by
  induction ts with
  | nil => simp [firstHit, answers]
  | cons t ts ih =>
    have h := ok t
    rw [firstHit]
    cases e : test t with
    | some x =>
      rw [e] at h
      exact ⟨⟨t, List.mem_cons_self, h.1⟩, h.2⟩
    | none =>
      rw [e] at h
      simp only
      cases a : firstHit test ts with
      | none =>
        rw [a] at ih
        rintro x ⟨⟨u, hu, ux⟩, px⟩
        rcases List.mem_cons.mp hu with rfl | mem
        · exact h x ⟨ux, px⟩
        · exact ih x ⟨⟨u, mem, ux⟩, px⟩
      | some x =>
        rw [a] at ih
        obtain ⟨⟨u, hu, ux⟩, px⟩ := ih
        exact ⟨⟨u, List.mem_cons_of_mem _ hu, ux⟩, px⟩

theorem search (n lo hi : Nat) (size : hi ≤ 2^n) (P : Nat → Prop)
    (test : Tile → Option Nat)
    (ok : ∀ t, answers (fun x => inside x t ∧ P x) (test t)) :
    answers (fun x => (lo ≤ x ∧ x < hi) ∧ P x) (firstHit test (cover n lo hi)) := by
  have h := correct_list P test ok (cover n lo hi)
  simp only [exact_cover n lo hi _ size] at h
  exact h

#print axioms price
#print axioms search
#print axioms exact_cover
end ReturnCheck
