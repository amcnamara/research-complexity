import Std

namespace Polylog

/-- Length k over d optional and s required letters. After the first use of
    a required letter it joins the optional alphabet. -/
def patterns : Nat → Nat → Nat → Nat
  | 0, _, s => if s = 0 then 1 else 0
  | k+1, d, s => d * patterns k d s + s * patterns k (d+1) (s-1)

theorem constants (k d : Nat) : patterns k d 0 = d^k := by
  induction k with
  | zero => simp [patterns]
  | succ k ih => simp [patterns, ih, Nat.pow_succ, Nat.mul_comm]

theorem absent (k d s : Nat) (h : k < s) : patterns k d s = 0 := by
  induction k generalizing d s with
  | zero => simp [patterns, show s ≠ 0 by omega]
  | succ k ih =>
    rw [patterns, ih d s (by omega), ih (d+1) (s-1) (by omega)]
    simp

theorem patternBound (k d s : Nat) : patterns k d s ≤ (d+s)^k := by
  induction k generalizing d s with
  | zero => simp [patterns]; split <;> omega
  | succ k ih =>
    cases s with
    | zero => simp [constants]
    | succ s =>
      rw [patterns, Nat.pow_succ, Nat.mul_comm _ (d+(s+1)), Nat.add_mul d (s+1),
          Nat.succ_sub_one]
      have h := ih (d+1) s
      rw [show d+1+s = d+(s+1) by omega] at h
      exact Nat.add_le_add (Nat.mul_le_mul_left _ (ih _ _)) (Nat.mul_le_mul_left _ h)

theorem capacity (k d s : Nat) : patterns k d s ≤ (d+k)^k := by
  by_cases h : k < s
  · rw [absent k d s h]; omega
  exact Nat.le_trans (patternBound k d s) (Nat.pow_le_pow_left (by omega) _)

/-- One optional letter is either unused or required. -/
theorem splitLetter (k d s : Nat) :
    patterns k d s + patterns k d (s+1) = patterns k (d+1) s := by
  induction k generalizing d s with
  | zero => simp [patterns]
  | succ k ih =>
    rw [patterns, patterns, patterns, Nat.add_mul, Nat.one_mul,
        Nat.add_mul, Nat.one_mul, Nat.succ_sub_one]
    cases s with
    | zero =>
      simp only [Nat.zero_mul, Nat.add_zero]
      have h := congrArg (fun x => d * x) (ih d 0)
      simp only [Nat.mul_add] at h
      omega
    | succ s =>
      rw [Nat.succ_sub_one]
      have h := congrArg (fun x => d * x) (ih d (s+1))
      have g := congrArg (fun x => (s+1) * x) (ih (d+1) s)
      simp only [Nat.mul_add] at h g
      omega

abbrev Key := List Bool × Nat

def weight : List Bool → Nat
  | [] => 0
  | false :: rest => weight rest
  | true :: rest => weight rest + 1

def put (b : Bool) (v : Key) : Key := (b :: v.1, v.2)

/-- Each bit chooses whether to use that selector. The offset s counts
    earlier required levels whose bits have already been fixed. -/
def keys (k d : Nat) : Nat → Nat → List Key
  | 0, s => (List.range (patterns k d s)).map (fun i => ([], i))
  | m+1, s => (keys k d m s).map (put false) ++ (keys k d m (s+1)).map (put true)

theorem keyCount (k d m s : Nat) :
    (keys k d m s).length = patterns k (d+m) s := by
  induction m generalizing s with
  | zero => simp [keys]
  | succ m ih =>
    rw [keys, List.length_append, List.length_map, List.length_map,
        ih, ih, splitLetter, Nat.add_assoc]

theorem addresses (k d m : Nat) : (keys k d m 0).length = (d+m)^k := by
  rw [keyCount, constants]

theorem keyBound (k d m s : Nat) : (keys k d m s).length ≤ 2^m * (d+k)^k := by
  induction m generalizing s with
  | zero => simpa [keys] using capacity k d s
  | succ m ih =>
    rw [keys, List.length_append, List.length_map, List.length_map,
        Nat.pow_succ, Nat.mul_two, Nat.add_mul]
    exact Nat.add_le_add (ih s) (ih (s+1))

theorem memKeys (k d m s : Nat) (xs : List Bool) (i : Nat) :
    (xs, i) ∈ keys k d m s ↔ xs.length = m ∧ i < patterns k d (s + weight xs) := by
  induction m generalizing s xs with
  | zero => simp [keys]; cases xs <;> simp [weight]
  | succ m ih =>
    cases xs with
    | nil => simp [keys, put]
    | cons b xs =>
      have push (a : Bool) (vs : List Key) :
          (b::xs, i) ∈ vs.map (put a) ↔ b = a ∧ (xs, i) ∈ vs := by
        constructor
        · intro h
          obtain ⟨⟨ys, j⟩, v, eq⟩ := List.mem_map.mp h
          simp only [put, Prod.mk.injEq, List.cons.injEq] at eq
          rcases eq with ⟨⟨rfl, rfl⟩, rfl⟩
          exact ⟨rfl, v⟩
        · rintro ⟨rfl, h⟩
          exact List.mem_map.mpr ⟨(xs,i), h, rfl⟩
      rw [keys, List.mem_append, push, push, ih, ih]
      cases b <;> simp [weight, Nat.add_assoc, Nat.add_comm 1]

theorem distinct (k d m s : Nat) : (keys k d m s).Nodup := by
  induction m generalizing s with
  | zero =>
    rw [keys]
    exact List.pairwise_map.mpr (List.Pairwise.imp (by simp) List.nodup_range)
  | succ m ih =>
    have step (b : Bool) (a : Nat) : ((keys k d m a).map (put b)).Nodup := by
      apply List.pairwise_map.mpr
      apply List.Pairwise.imp _ (ih a)
      intro v w ne h
      apply ne
      simpa [put, Prod.ext_iff] using h
    rw [keys]
    refine List.pairwise_append.mpr ⟨step _ _, step _ _, ?_⟩
    intro x hx y hy
    obtain ⟨v, _, rfl⟩ := List.mem_map.mp hx
    obtain ⟨w, _, rfl⟩ := List.mem_map.mp hy
    simp [put]

/-- Count an arbitrary list of distinct successful keys. A missing key
    strictly decreases the upper bound even with other malformed vertices. -/
theorem reserve (xs ys : List Key) (nd : xs.Nodup) (sub : ∀ x ∈ xs, x ∈ ys) :
    xs.length ≤ ys.length ∧ (xs.length = ys.length → ∀ y ∈ ys, y ∈ xs) := by
  induction xs generalizing ys with
  | nil =>
    refine ⟨Nat.zero_le _, ?_⟩
    intro h
    have eq := List.length_eq_zero_iff.mp h.symm
    simp [eq]
  | cons a xs ih =>
    have ha := sub a (by simp)
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    have h : ∀ x ∈ xs, x ∈ ys.erase a := by
      intro x hx
      have ne : x ≠ a := by rintro rfl; exact fresh hx
      exact (List.mem_erase_of_ne ne).mpr (sub x (by simp [hx]))
    obtain ⟨le, full⟩ := ih _ tail h
    have len := List.length_erase_of_mem ha
    have pos : ys.length ≠ 0 := by
      intro eq
      simp [List.length_eq_zero_iff.mp eq] at ha
    rw [List.length_cons]
    refine ⟨by omega, ?_⟩
    intro eq y hy
    by_cases he : y = a
    · simp [he]
    · exact List.mem_cons_of_mem a (full (by omega) y ((List.mem_erase_of_ne he).mpr hy))

/-- L is the rounded logarithm. Only its upper power inequality is needed
    for the soundness direction. Excess includes each failed selector. -/
theorem saturation (k d m r n L excess : Nat) (votes : List Key)
    (positive : 0 < k) (base : 1 < r)
    (nd : votes.Nodup)
    (valid : ∀ v ∈ votes, v.1.length = m ∧ v.2 < patterns k d (weight v.1))
    (floor : r^(d+m) + excess ≤ n+1)
    (rounds : n+1 ≤ r^L) (wins : L^k ≤ votes.length) :
    L = d+m ∧ n+1 = r^(d+m) ∧ excess = 0 ∧ votes.length = (d+m)^k ∧
    ∀ v ∈ keys k d m 0, v ∈ votes := by
  have sub : ∀ v ∈ votes, v ∈ keys k d m 0 := by
    rintro ⟨xs, i⟩ hv
    rw [memKeys, Nat.zero_add]
    exact valid _ hv
  obtain ⟨le, full⟩ := reserve votes _ nd sub
  rw [addresses] at le full
  have first : d+m ≤ L := (Nat.pow_le_pow_iff_right base).mp (by omega)
  have eq : L = d+m := by
    by_cases h : L = d+m
    · exact h
    have gt : (d+m)^k < L^k := Nat.pow_lt_pow_left (by omega) (by omega)
    omega
  subst L
  exact ⟨rfl, by omega, by omega, by omega, full (by omega)⟩

theorem bothSigns (k d m r : Nat) (base : 1 < r) (room : 2*(d+k)^k+1 ≤ r^d) :
    (d+m)^k ≤ (r^(d+m)-1) - (d+m)^k := by
  have bound := keyBound k d m 0
  rw [addresses] at bound
  have h := Nat.mul_le_mul (Nat.pow_le_pow_left (show 2 ≤ r by omega) m) room
  rw [Nat.mul_add, Nat.mul_one, ← Nat.pow_add, Nat.add_comm m d,
      Nat.mul_comm 2 ((d+k)^k), ← Nat.mul_assoc] at h
  have pos : 0 < 2^m := Nat.pow_pos (by decide)
  omega

#print axioms addresses
#print axioms distinct
#print axioms memKeys
#print axioms saturation
#print axioms bothSigns
end Polylog
