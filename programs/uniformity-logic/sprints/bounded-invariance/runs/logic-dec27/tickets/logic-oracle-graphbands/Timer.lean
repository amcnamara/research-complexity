import Std.Tactic

/- D = p + 1. Everything up to and including separation uses actual Nat division,
   the bit length at the left endpoint and the exact squared timer. -/
namespace GraphBands

def image (c p j : Nat) := 2 * c * ((j + 2) ^ (p + 1) + 2 * (j + 2)) ^ 2
def slope (c p j : Nat) := 2 * c * (j + 2) * ((j + 2) ^ p + 2) ^ 2
def denom (d v : Nat) := (v.log2 + 1) ^ d
def upper (d v : Nat) := v + v / denom d v

variable {c p j k n d i z : Nat}

theorem factor (c p j : Nat) : image c p j = slope c p j * (j + 2) := by
  unfold image slope
  rw [Nat.pow_succ (j + 2) p, ← Nat.add_mul, Nat.mul_pow, Nat.pow_two (j + 2)]
  ac_rfl

theorem slope_pos (hc : 0 < c) : 0 < slope c p j :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hc) (by omega))
    (Nat.pow_pos (by omega))

theorem slope_mono (c p : Nat) (h : j ≤ k) : slope c p j ≤ slope c p k := by
  have he := Nat.add_le_add_right h 2
  exact Nat.mul_le_mul (Nat.mul_le_mul_left _ he)
    (Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.pow_le_pow_left he p) 2) 2)

theorem increasing (hc : 0 < c) (h : j < k) : image c p j < image c p k := by
  rw [factor, factor]
  exact Nat.lt_of_lt_of_le
    (Nat.mul_lt_mul_of_pos_left (Nat.add_lt_add_right h 2) (slope_pos hc))
    (Nat.mul_le_mul_right _ (slope_mono c p (Nat.le_of_lt h)))

theorem transfer (hc : 0 < c)
    (h : j + 2 < (k - j) * denom d (image c p j)) :
    upper d (image c p j) < image c p k := by
  have hj : j ≤ k := by
    by_cases hl : j ≤ k
    · exact hl
    · rw [Nat.sub_eq_zero_of_le (by omega : k ≤ j), Nat.zero_mul] at h
      omega
  have hdiv : image c p j / denom d (image c p j) < slope c p j * (k - j) := by
    apply (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by omega))).mpr
    rw [Nat.mul_assoc]
    calc
      image c p j = slope c p j * (j + 2) := factor c p j
      _ < _ := Nat.mul_lt_mul_of_pos_left h (slope_pos hc)
  unfold upper
  refine Nat.lt_of_lt_of_le (Nat.add_lt_add_left hdiv _) ?_
  rw [factor, ← Nat.mul_add, show j + 2 + (k - j) = k + 2 by omega, factor]
  exact Nat.mul_le_mul_right _ (slope_mono c p hj)

theorem margin {m s M : Nat}
    (hi : i < m) (hz : 2 * z < s) (hM : 8 * m ≤ M)
    (hk : (m + i + 1) * s ≤ k) :
    (m + i) * s + z + 2 < (k - ((m + i) * s + z)) * M := by
  have hm : 1 ≤ m := by omega
  have hl := Nat.mul_le_mul_right s hm
  have hr := Nat.mul_le_mul_right s (show m + i + 1 ≤ m + m by omega)
  rw [Nat.one_mul] at hl
  rw [Nat.add_mul, Nat.one_mul, Nat.add_mul] at hk
  rw [Nat.add_mul, Nat.one_mul, Nat.add_mul, Nat.add_mul] at hr
  let g := k - ((m + i) * s + z)
  have hg : s ≤ 2 * g := by unfold g; rw [Nat.add_mul]; omega
  have hg' := Nat.mul_le_mul_left m hg
  rw [Nat.mul_left_comm m 2 g] at hg'
  have bound := Nat.mul_le_mul_right g hM
  rw [Nat.mul_assoc, Nat.mul_comm M] at bound
  apply Nat.lt_of_lt_of_le _ bound
  rw [Nat.add_mul]
  omega

theorem separation (hc : 0 < c) (hn : 0 < n) (hd : 0 < d)
    (hi : i < n ^ d) (hz : z < 2 ^ n)
    (hk : (n ^ d + i + 1) * 2 ^ (8 * n) ≤ k) :
    upper d (image c p ((n ^ d + i) * 2 ^ (8 * n) + z)) < image c p k := by
  let j := (n ^ d + i) * 2 ^ (8 * n) + z
  have hj : 2 ^ (8 * n) ≤ j := by
    have hm : 1 ≤ n ^ d + i := by omega
    have hl := Nat.mul_le_mul_right (2 ^ (8 * n)) hm
    rw [Nat.one_mul] at hl
    unfold j
    omega
  have hs : 1 ≤ slope c p j := slope_pos hc
  have hg : j + 2 ≤ image c p j := by
    rw [factor]
    simpa only [Nat.one_mul] using Nat.mul_le_mul_right (j + 2) hs
  have hb : 8 * n ≤ (image c p j).log2 + 1 := by
    have hl := (Nat.le_log2 (n := image c p j) (by omega)).mpr
      (show 2 ^ (8 * n) ≤ image c p j by omega)
    omega
  have hD : 8 * n ^ d ≤ denom d (image c p j) := by
    have he : 8 ≤ 8 ^ d := by
      simpa only [Nat.pow_one] using Nat.pow_le_pow_right (by decide : 0 < 8) hd
    have hm := Nat.pow_le_pow_left hb d
    rw [Nat.mul_pow] at hm
    exact Nat.le_trans (Nat.mul_le_mul_right _ he) hm
  have hz' : 2 * z < 2 ^ (8 * n) := by
    have hv := Nat.pow_le_pow_right (by decide : 0 < 2) (show n + 1 ≤ 8 * n by omega)
    rw [Nat.pow_succ] at hv
    omega
  exact transfer hc (margin hi hz' hD hk)

#print axioms separation

/- The graph premise excludes every extra size. The source premise excludes
   successes in the unused part of the current section. -/
def hit (S : Nat → Prop) (d v : Nat) : Prop :=
  ∃ y, S y ∧ v ≤ y ∧ y ≤ upper d v

def base (n d i : Nat) := (n ^ d + i) * 2 ^ (8 * n)

variable {S A : Nat → Prop}

theorem sandwich (hc : 0 < c) (hn : 0 < n) (hd : 0 < d)
    (hi : i < n ^ d) (hz : z < 2 ^ n)
    (spec : ∀ v, S v ↔ ∃ t, A t ∧ v = image c p t)
    (blank : ∀ t, A t → base n d i ≤ t → t < (n ^ d + i + 1) * 2 ^ (8 * n) →
      t < base n d i + 2 ^ n) :
    (A (base n d i + z) → hit S d (image c p (base n d i + z))) ∧
    (hit S d (image c p (base n d i + z)) →
      ∃ u, z ≤ u ∧ u < 2 ^ n ∧ A (base n d i + u)) := by
  constructor
  · intro ha
    exact ⟨_, (spec _).mpr ⟨_, ha, rfl⟩, Nat.le_refl _, Nat.le_add_right _ _⟩
  · rintro ⟨v, hv, lo, up⟩
    obtain ⟨t, ht, rfl⟩ := (spec v).mp hv
    have left : base n d i + z ≤ t := by
      exact Nat.le_of_not_lt (fun h => Nat.not_lt_of_le lo (increasing hc h))
    have right : t < (n ^ d + i + 1) * 2 ^ (8 * n) := by
      exact Nat.lt_of_not_ge (fun h => Nat.not_lt_of_le up (separation hc hn hd hi hz h))
    have hb := blank t ht (by omega) right
    refine ⟨t - base n d i, by omega, by omega, ?_⟩
    rwa [Nat.add_sub_of_le (by omega : base n d i ≤ t)]

def lastAt (P : Nat → Prop) (w z : Nat) : Prop :=
  z < w ∧ P z ∧ ∀ y, y < w → P y → y ≤ z

theorem same_last {P B : Nat → Prop} {w : Nat}
    (sand : ∀ u, u < w → (P u → B u) ∧ (B u → ∃ y, u ≤ y ∧ y < w ∧ P y)) :
    lastAt B w z ↔ lastAt P w z := by
  constructor
  · rintro ⟨hz, bz, bound⟩
    obtain ⟨y, le, hy, py⟩ := (sand z hz).2 bz
    have eq := Nat.le_antisymm le (bound y hy ((sand y hy).1 py))
    exact ⟨hz, eq.symm ▸ py, fun u hu pu => bound u hu ((sand u hu).1 pu)⟩
  · rintro ⟨hz, pz, bound⟩
    refine ⟨hz, (sand z hz).1 pz, ?_⟩
    intro u hu bu
    obtain ⟨y, le, hy, py⟩ := (sand u hu).2 bu
    exact Nat.le_trans le (bound y hy py)

theorem scan (hc : 0 < c) (hn : 0 < n) (hd : 0 < d)
    (hi : i < n ^ d) (spec : ∀ v, S v ↔ ∃ t, A t ∧ v = image c p t)
    (blank : ∀ t, A t → base n d i ≤ t → t < (n ^ d + i + 1) * 2 ^ (8 * n) →
      t < base n d i + 2 ^ n) :
    lastAt (fun u => hit S d (image c p (base n d i + u))) (2 ^ n) z ↔
      lastAt (fun u => A (base n d i + u)) (2 ^ n) z :=
  same_last (fun _ hu => sandwich hc hn hd hi hu spec blank)

theorem extrema {a b l r x w : Nat}
    (hx : l ≤ x ∧ x ≤ r) (hr : r < l + w)
    (hq : a ≤ x ∧ x ≤ b) (hw : a + w ≤ b + 1) :
    (a ≤ l ∧ l ≤ b) ∨ (a ≤ r ∧ r ≤ b) := by omega

#print axioms sandwich
#print axioms scan
#print axioms extrema

/- For the fixed-sentence consequence, a is the leftmost h-bit numeral
   and m is h^d. Use b = ceil(a/m) and t = floor((N-a)/b). -/
def width (a m : Nat) := (a - 1) / m + 1
def cell (a m N : Nat) := (N - a) / width a m
def cut (a m N : Nat) := a + (cell a m N + 1) * width a m

theorem lengths {a m N : Nat} (hm : 0 < m) (lo : a ≤ N) (hi : N < 2 * a) :
    cell a m N < m ∧ N < cut a m N ∧ cut a m N ≤ N + width a m ∧
    width a m ≤ N / m + 1 ∧ N / m + 1 ≤ 2 * width a m := by
  have hw : 0 < width a m := Nat.succ_pos _
  have hab : a - 1 < width a m * m :=
    (Nat.div_lt_iff_lt_mul hm).mp (Nat.lt_succ_self _)
  have ha : a ≤ m * width a m := by rw [Nat.mul_comm]; omega
  have ht : cell a m N < m := (Nat.div_lt_iff_lt_mul hw).mpr (by omega)
  have hfirst : N - a < (cell a m N + 1) * width a m :=
    (Nat.div_lt_iff_lt_mul hw).mp (Nat.lt_succ_self _)
  have hsecond : cell a m N * width a m ≤ N - a := Nat.div_mul_le_self _ _
  have hthird : (a - 1) / m ≤ N / m :=
    (Nat.le_div_iff_mul_le hm).mpr (Nat.le_trans (Nat.div_mul_le_self _ _) (by omega))
  have hlast : N / m < 2 * width a m := by
    apply (Nat.div_lt_iff_lt_mul hm).mpr
    rw [Nat.mul_assoc]
    omega
  refine ⟨ht, ?_, ?_, Nat.succ_le_succ hthird, hlast⟩
  · unfold cut
    omega
  · unfold cut
    rw [Nat.add_mul, Nat.one_mul]
    omega

theorem two_calls {a m N v : Nat} (hm : 0 < m) (lo : a ≤ N) (hi : N < 2 * a) :
    let q := cut a m N
    let b := width a m
    let r := N + N / m
    (N ≤ v ∧ v ≤ r) ↔
      (∃ u, u < b ∧ v + 1 + u = q ∧ u ≤ q - 1 - N) ∨
      (q ≤ r ∧ ∃ u, u < 2 * b ∧ v = q + u ∧ u ≤ r - q) := by
  obtain ⟨_, hq, hle, low, high⟩ := lengths hm lo hi
  intro q b r
  unfold q b r
  constructor
  · intro hv
    by_cases h : v < cut a m N
    · exact Or.inl ⟨cut a m N - 1 - v, by omega, by omega, by omega⟩
    · exact Or.inr ⟨by omega, v - cut a m N, by omega, by omega, by omega⟩
  · rintro (⟨u, hu, eq, lim⟩ | ⟨hle', u, hu, eq, lim⟩) <;> omega

#print axioms lengths
#print axioms two_calls

end GraphBands
