import Std

/-! Relabeling may have fixed points. Only the exhibited tables are distinct.
The other proofs check the two commutators on five or six moving letters. -/
namespace JointSlot

variable {X : Type}

def copies (rs : List X) (ps : List (X → X)) :=
  rs.flatMap fun r => ps.map fun p => p r

theorem capacity (rs : List X) (ps : List (X → X)) :
    (copies rs ps).length = rs.length * ps.length := by
  induction rs with
  | nil => simp [copies]
  | cons r rs ih =>
    unfold copies at *
    simp only [List.flatMap_cons, List.length_append, List.length_map, List.length_cons,
      ih, Nat.succ_mul]
    omega

theorem room (xs ys : List X) (nd : xs.Nodup) (cov : ∀ x ∈ xs, x ∈ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨absent, nodup⟩ := List.nodup_cons.mp nd
    obtain ⟨us, vs, rfl⟩ := List.mem_iff_append.mp (cov x (by simp))
    have h : xs.length ≤ (us ++ vs).length := by
      apply ih _ nodup
      intro y hy
      have mem := cov y (List.mem_cons.mpr (.inr hy))
      rw [List.mem_append, List.mem_cons] at mem
      rcases mem with hu | eq | hv
      · exact List.mem_append.mpr (.inl hu)
      · subst y
        exact (absent hy).elim
      · exact List.mem_append.mpr (.inr hv)
    simp only [List.length_append, List.length_cons] at h ⊢
    omega

theorem strict (xs rs : List X) (ps : List (X → X)) (old b : Nat)
    (nd : xs.Nodup) (many : xs.length = 2^b)
    (cov : ∀ x ∈ xs, ∃ r ∈ rs, ∃ p ∈ ps, p r = x)
    (enough : old * ps.length < 2^b) : old < rs.length := by
  have le : xs.length ≤ (copies rs ps).length := by
    apply room _ _ nd
    intro x hx
    obtain ⟨r, hr, p, hp, eq⟩ := cov x hx
    exact List.mem_flatMap.mpr ⟨r, hr, List.mem_map.mpr ⟨p, hp, eq⟩⟩
  rw [capacity, many] at le
  exact Nat.lt_of_not_ge fun h =>
    (Nat.not_lt_of_ge (Nat.le_trans le (Nat.mul_le_mul_right _ h))) enough

-- A permutation is its list of images, on letters 1 to 6. All calls here
-- use literal permutations. Letter 6 is fixed in the involution case.
abbrev Perm := List Nat

def image (a : Perm) (i : Nat) := a[i-1]?.getD 0
def mul (a b : Perm) : Perm := b.map (image a)
def inverse (a : Perm) : Perm := [1,2,3,4,5,6].map fun i => a.idxOf i + 1
def move (a p : Perm) := mul (mul (inverse p) a) p
def bracket (a b : Perm) := mul (mul (mul a b) (inverse a)) (inverse b)
def star : Perm := [2,3,1,4,5,6]
def one : Perm := [1,2,3,4,5,6]

def transfer (x a s : Perm) :=
  let f := bracket (mul (inverse x) a) s
  let d := move (inverse x) f
  let p := bracket (mul x d) s
  (move a p, d)

def both (x y d : Perm) : Bool :=
  transfer x x one == (x, inverse x) &&
  transfer x y one == (y, inverse x) &&
  transfer x x star == (x, inverse x) &&
  transfer x y star == (x, d) &&
  x != y && d != inverse x

set_option maxRecDepth 4000
set_option maxHeartbeats 2000000

theorem involution :
    both [2,1,4,3,5,6] [5,2,4,3,1,6] [1,4,5,2,3,6] = true := by decide +kernel

theorem fourCycle :
    both [2,3,4,1,6,5] [4,1,2,3,6,5] [2,3,4,1,6,5] = true := by decide +kernel

-- Exact input and output of the interaction at the distinguished torus
-- table. The last two entries are slot ports 8 and 9.
abbrev Word := List Int
def rev (w : Word) : Word := w.reverse.map Neg.neg
def loop (i : Int) (route : Word) : Word :=
  route ++ [i+1,i,i,i+1] ++ rev route
def interaction : Word :=
  let d : Word := [3,2,3,5,4]
  let a := loop 1 [7,6,5,4,3]
  let b := loop 3 [7,6,5]
  let u := rev (a ++ a)
  let v := rev (b ++ b ++ b)
  d ++ u ++ v ++ rev u ++ rev v ++ rev d

def exchange (pos : Bool) : Nat → List Perm → List Perm
  | 0, a :: b :: t =>
      if pos then b :: move a b :: t else move b (inverse a) :: a :: t
  | i+1, a :: t => a :: exchange pos i t
  | _, _ => []

def run (xs : List Perm) (w : Word) :=
  w.foldl (fun t i => exchange (decide (i > 0)) (i.natAbs-1) t) xs

def a : Perm := [2,1,4,3,5,6]
def u : Perm := [1,5,4,3,2,6]
def v : Perm := [3,2,1,5,4,6]
def torus : Word :=
  let c : Word := [2,3,4,5,3,4]
  c ++ [1,2,1,2,1,2,1,2,1,2] ++ rev c

theorem closes : run [u,u,v,v,a,a] torus = [u,u,v,v,a,a] := by decide +kernel

theorem count : interaction.length = 126 := by decide +kernel

theorem commuting :
    (run [u,u,v,v,a,a,a,a,a] interaction).drop 7 = [[4,3,2,1,5,6], a] := by
  decide +kernel

-- Numbers of choices at a fixed meridian for the ordinary torus copies,
-- indexed by longitude parity. After an odd number the odd class dominates.
def choices : Nat → Nat × Nat
  | 0 => (1, 0)
  | n+1 =>
    let t := choices n
    (t.1 + 8*t.2, t.2 + 8*t.1)

theorem evenBias (n : Nat) : (choices (2*n)).2 < (choices (2*n)).1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.mul_succ]
    simp only [choices]
    omega

theorem afterToggle (n : Nat) :
    let q := 2*n+1
    (choices (q+1)).2 < 9*(choices q).2 := by
  have h := evenBias n
  dsimp only [choices]
  omega

#print axioms strict
#print axioms involution
#print axioms fourCycle
#print axioms closes
#print axioms count
#print axioms commuting
#print axioms afterToggle
end JointSlot
