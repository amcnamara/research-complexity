import Std

/- Finite core of image.md (1). Indices are global visit numbers. The
   schedule can be extended by fixed points beyond its last visit. -/

namespace SparseImage

def before (s : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => before s n + s n

theorem agree {f g : Nat → Nat} {n : Nat} (h : ∀ i < n, f i = g i) :
    before f n = before g n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [before, before, h n (by omega), ih (fun i hi => h i (by omega))]

theorem remove (f : Nat → Nat) {i n : Nat} (hi : i < n) :
    before (fun j => if j = i then 0 else f j) n + f i = before f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [before, before]
    by_cases hn : n = i
    · subst n
      have ht : before (fun j => if j = i then 0 else f j) i = before f i := by
        apply agree
        intro j hj
        exact if_neg (by omega)
      rw [ht, if_pos rfl, Nat.add_zero]
    · rw [if_neg hn]
      have := ih (by omega)
      omega

/-- A partial injection may discard weight, but cannot create it. -/
theorem injectWeight {n m : Nat} (σ : Nat → Nat) (f : Nat → Nat)
    (inside : ∀ i < n, σ i < m)
    (inj : ∀ i < n, ∀ j < n, σ i = σ j → i = j) :
    before (fun i => f (σ i)) n ≤ before f m := by
  induction n generalizing f with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    let g := fun j => if j = σ n then 0 else f j
    have eq : before (fun i => f (σ i)) n = before (fun i => g (σ i)) n := by
      apply agree
      intro i hi
      have hne : σ i ≠ σ n := by
        intro h
        have := inj i (by omega) n (by omega) h
        omega
      exact (if_neg hne).symm
    have bound := ih g (fun i hi => inside i (by omega))
      (fun i hi j hj => inj i (by omega) j (by omega))
    rw [before, eq]
    calc
      _ ≤ before g m + f (σ n) := Nat.add_le_add_right bound _
      _ = before f m := remove f (inside n (by omega))

/-- Fixed visits do not move. The moved visits are those of two tiles,
    paired in increasing order from each side. -/
structure Exchange (σ : Nat → Nat) (side : Nat → Bool) : Prop where
  twice : ∀ i, σ (σ i) = i
  opposite : ∀ i, σ i ≠ i → side (σ i) ≠ side i
  ordered : ∀ i j, i < j → σ i ≠ i → σ j ≠ j → side i = side j → σ i < σ j

namespace Exchange

variable {σ : Nat → Nat} {side : Nat → Bool}

theorem injective (e : Exchange σ side) {i j : Nat} (h : σ i = σ j) : i = j := by
  simpa only [e.twice] using congrArg σ h

/-- Permuting all fragments preserves their total length. -/
theorem total (e : Exchange σ side) (s : Nat → Nat) {n : Nat}
    (closed : ∀ i < n, σ i < n) :
    before (fun i => s (σ i)) n = before s n := by
  have b : ∀ i < n, ∀ j < n, σ i = σ j → i = j :=
    fun _ _ _ _ h => e.injective h
  apply Nat.le_antisymm (injectWeight σ s closed b)
  simpa only [e.twice] using injectWeight σ (fun i => s (σ i)) closed b

theorem earlier (e : Exchange σ side) {a i : Nat} (ha : a < σ a) (hi : i < a) :
    σ i < σ a ∧ σ i ≠ a := by
  constructor
  · by_cases fi : σ i = i
    · omega
    by_cases one : side i = side a
    · exact e.ordered i a hi fi (by omega) one
    have diff := e.opposite a (by omega)
    have other : side i = side (σ a) := by
      cases h : side a <;> cases h' : side i <;> cases h'' : side (σ a) <;>
        simp_all
    have h := e.ordered i (σ a) (by omega) fi (by rw [e.twice]; omega) other
    rw [e.twice] at h
    omega
  · intro h
    have eq := congrArg σ h
    rw [e.twice] at eq
    omega

/-- The exchanged start is earlier by at least the entire length of the
    displaced visit, even with zero lengths and interleaved returns. -/
theorem displacement (e : Exchange σ side) (s : Nat → Nat) {a : Nat} (ha : a < σ a) :
    before (fun i => s (σ i)) a + s a ≤ before s (σ a) := by
  let g := fun j => if j = a then 0 else s j
  have h := injectWeight (n := a) (m := σ a) σ g
    (fun i hi => (e.earlier ha hi).1) (fun _ _ _ _ h => e.injective h)
  have eq : before (fun i => s (σ i)) a = before (fun i => g (σ i)) a := by
    apply agree
    intro i hi
    exact (if_neg (e.earlier ha hi).2).symm
  rw [eq]
  calc
    _ ≤ before g (σ a) + s a := Nat.add_le_add_right h _
    _ = before s (σ a) := remove s ha

end Exchange

theorem samePhase (f g : Nat → Nat) {n p : Nat}
    (lengths : ∀ i < n, f i % p = g i % p) :
    before f n % p = before g n % p := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [before, before, Nat.add_mod, Nat.add_mod (before g n),
      lengths n (by omega), ih (fun i hi => lengths i (by omega))]

/-- Only positions of complete factors matter. Words have arbitrary
    values outside the first N bits. -/
def Located (N p L : Nat) (ok : (Nat → Bool) → Prop) : Prop :=
  ∀ x y, ok x → ok y → ∀ u v, u + L ≤ N → v + L ≤ N → u % p = v % p →
    (∀ r < L, x (u + r) = y (v + r)) → u = v

/-- A tape-specific exchange supplies a second accepted word z carrying
    the fragment from σ a at visit a. Its local record preserves the
    residue at entry and exit. These hypotheses imply that the second
    of two matched visits cannot be long if the first consumes a bit. -/
theorem noLongPair {σ : Nat → Nat} {side : Nat → Bool} (e : Exchange σ side)
    {s : Nat → Nat} {a N p L : Nat} {ok : (Nat → Bool) → Prop}
    (pos : Located N p L ok) (ha : a < σ a)
    (orig : before s (σ a) + s (σ a) ≤ N)
    (progress : 0 < s a)
    (entry : before s a % p = before s (σ a) % p)
    (lengths : ∀ i < a, s (σ i) % p = s i % p)
    {x z : Nat → Bool} (hx : ok x) (hz : ok z)
    (carried : ∀ r < s (σ a),
      z (before (fun i => s (σ i)) a + r) = x (before s (σ a) + r)) :
    s (σ a) < L := by
  have move := e.displacement s ha
  have phase := (samePhase _ _ lengths).trans entry
  by_cases large : L ≤ s (σ a)
  · have := pos z x hz hx (before (fun i => s (σ i)) a) (before s (σ a))
      (by omega) (by omega) phase (fun r hr => carried r (by omega))
    omega
  · omega

/-- The finite count, for a given listing of the long, lightly visited
    tiles. The code is the short record together with a chosen long
    local rank. The noncollision premise comes from noLongPair. -/
theorem lightBound (n R h : Nat) (record rank : Nat → Nat)
    (hr : ∀ i < n, record i < R) (hj : ∀ i < n, rank i < h)
    (unique : ∀ i < n, ∀ j < n,
      record i = record j → rank i = rank j → i = j) :
    n ≤ R * h := by
  let code := fun i => record i * h + rank i
  have inside : ∀ i < n, code i < R * h := by
    intro i hi
    have bound := Nat.mul_le_mul_right h (hr i hi)
    rw [Nat.succ_mul] at bound
    unfold code
    have := hj i hi
    omega
  have cmp : ∀ i < n, ∀ j, record i < record j → code i < code j := by
    intro i hi j lt
    have bound := Nat.mul_le_mul_right h lt
    rw [Nat.succ_mul] at bound
    unfold code
    have := hj i hi
    omega
  have distinct : ∀ i < n, ∀ j < n, code i = code j → i = j := by
    intro i hi j hj' eq
    rcases Nat.lt_trichotomy (record i) (record j) with l | same | g
    · have := cmp _ hi j l
      omega
    · apply unique i hi j hj' same
      unfold code at eq
      rw [same] at eq
      omega
    · have := cmp _ hj' i g
      omega
  have unit : ∀ k, before (fun _ => 1) k = k := by
    intro k
    induction k <;> simp_all only [before, Nat.add_one]
  simpa only [unit] using injectWeight code (fun _ => 1) inside distinct

#print axioms Exchange.total
#print axioms Exchange.displacement
#print axioms samePhase
#print axioms noLongPair
#print axioms lightBound

end SparseImage
