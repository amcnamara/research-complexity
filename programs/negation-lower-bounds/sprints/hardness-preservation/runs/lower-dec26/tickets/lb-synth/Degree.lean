module
import all CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching
import all CslibFrontier.Computability.Circuit.Boolean.CliqueMatchings
import CslibFrontier.Computability.Circuit.Boolean.HalfCliqueNegations
import CslibFrontier.Computability.Circuit.Boolean.CliquePacking
import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import Mathlib.Tactic.Ring

/-!
Track the exponent in the published finite vote lemma. Use the pinned CF packing
and matching lemmas via Lean's module imports. All budgets apply separately to each coin outcome.
-/

open Cslib Cslib.Circuits Cslib.Circuits.Boolean
open Cslib.Circuits.Boolean.Signed Convexity

namespace LowerDegree

/-- If the block length is small enough to force too many independent
copies, the vote cost must exceed the monotone lower threshold. -/
theorem finite {N l b q s T : ℕ} {F : BooleanFunction N} {g : BooleanFunction l}
    (coverage : N ≤ 2304 * l * b) (packed : Packs F b g)
    (zero : g 0 = false) (hard : ¬ IsTest T g)
    {ι : Type*} [Fintype ι] (p : StdSimplex ℝ ι) (cir : ι → Circuit signature N 1)
    (size : ∀ i, (cir i).size ≤ s)
    (neg : ∀ i, (cir i).program.cost notCost ≤ q)
    (good : ∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
      ((decide ((cir j).eval interpretation x 0 = F x)).toNat : ℝ))
    (fits : 13824 * l * 2 ^ q ≤ N) (pos : 0 < l) :
    T < voteCost N s q := by
  by_contra! cheap
  have few := not_bound_of_packed packed zero (fun h => hard (h.mono cheap)) p cir size neg good
  have strict : b < 6 * 2 ^ q := by
    have := Nat.two_pow_pos q
    omega
  have bound : N < 13824 * l * 2 ^ q := calc
    N ≤ 2304 * l * b := coverage
    _ < 2304 * l * (6 * 2 ^ q) := Nat.mul_lt_mul_of_pos_left strict (by omega)
    _ = 13824 * l * 2 ^ q := by ring
  exact (not_lt_of_ge fits) bound

private theorem sampleBounds {N q : ℕ} (small : 2 ^ q ≤ N) :
    let R := 64 * (N + 1) * 2 ^ 4 * 2 ^ q
    R ≤ 2048 * N ^ 2 ∧ R + 1 ≤ 4096 * N ^ 2 := by
  intro R
  have p := lt_of_lt_of_le (Nat.two_pow_pos q) small
  have leR : R ≤ 2048 * N ^ 2 := calc
    R ≤ 64 * (2 * N) * 2 ^ 4 * N := Nat.mul_le_mul
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))) small
    _ = 2048 * N ^ 2 := by ring
  have leR' : R + 1 ≤ 4096 * N ^ 2 := by
    have : 0 < N ^ 2 := Nat.pow_pos p
    omega
  exact ⟨leR, leR'⟩

/-- A single onset for the cost estimate, independent of A. -/
theorem cost {N A q : ℕ} (large : 2 ^ 44 ≤ N) (small : 2 ^ q ≤ N) :
    voteCost N (N ^ A) q ≤ N ^ (A + 7) := by
  let R := 64 * (N + 1) * 2 ^ 4 * 2 ^ q
  have p : 0 < N := by omega
  obtain ⟨leR, leR'⟩ := sampleBounds small
  have x : N ^ A + q + 1 ≤ 3 * N ^ (A + 1) := by
    have hq := (Nat.lt_two_pow_self (n := q)).trans_le small
    have ha := Nat.pow_le_pow_right p (show A ≤ A + 1 by omega)
    have hn : N ≤ N ^ (A + 1) := Nat.le_self_pow (Nat.succ_ne_zero A) N
    omega
  change R * (N ^ A + q + 1) + 40 * (R + 1) ^ 3 + 4 + 2 ≤ _
  have h₁ := Nat.pow_le_pow_right p (show A + 3 ≤ A + 6 by omega)
  have h₂ := Nat.pow_le_pow_right p (show 6 ≤ A + 6 by omega)
  have h₃ : 0 < N ^ (A + 6) := Nat.pow_pos p
  calc
    _ ≤ 2048 * N ^ 2 * (3 * N ^ (A + 1)) + 40 * (4096 * N ^ 2) ^ 3 + 4 + 2 := by
      gcongr
    _ = 6144 * N ^ (A + 3) + 2748779069440 * N ^ 6 + 6 := by ring
    _ ≤ 2 ^ 44 * N ^ (A + 6) := by omega
    _ ≤ N * N ^ (A + 6) := Nat.mul_le_mul_right _ large
    _ = N ^ (A + 7) := (pow_succ' _ _).symm

theorem block {N A q c : ℕ} (pos : 0 < c) (large : 2 ^ 44 ≤ N) (small : 2 ^ q ≤ N) :
    voteCost N (N ^ A) q ≤ 2 ^ (c * (A + 7) * (Nat.log 2 N + 1) / c) := by
  rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ pos, Nat.pow_mul']
  exact (cost large small).trans
    (Nat.pow_le_pow_left (Nat.lt_pow_succ_log_self Nat.one_lt_two N).le (A + 7))

#print axioms finite
#print axioms cost
#print axioms block

open Cslib.BitString.Graph Filter CliqueMatchings

def cap (v : ℕ) : ℕ :=
  let p := Nat.log 2 v
  2 ^ (p / (5 * (2 + Nat.clog 2 p)))

theorem capFits {l v : ℕ} (hv : 0 < v) (h : l ≤ cap v) :
    Fintype.card (Position (Nat.clog 2 l)) ^ 5 ≤ v := by
  let p := Nat.log 2 v
  let w := 2 + Nat.clog 2 p
  let k := Nat.clog 2 l
  have hk : k ≤ p / (5 * w) := Nat.clog_le_of_le_pow h
  have kh : k ≤ p := hk.trans (Nat.div_le_self _ _)
  have hk' : 5 * w * k ≤ p := (Nat.mul_le_mul_left _ hk).trans (Nat.mul_div_le _ _)
  have hbase : 4 * k ≤ 2 ^ w := by
    unfold w
    rw [pow_add]
    exact Nat.mul_le_mul_left 4 (kh.trans (Nat.le_pow_clog Nat.one_lt_two p))
  calc
    Fintype.card (Position k) ^ 5 = ((4 * k) ^ k) ^ 5 := by
      rw [position_card, point_card, BitString.card, ← mul_pow,
        show 2 * k * 2 = 4 * k by omega]
    _ ≤ ((2 ^ w) ^ k) ^ 5 := Nat.pow_le_pow_left (Nat.pow_le_pow_left hbase _) _
    _ = 2 ^ (5 * w * k) := by rw [← pow_mul, ← pow_mul]; congr 1; ring
    _ ≤ 2 ^ p := Nat.pow_le_pow_right Nat.two_pos hk'
    _ ≤ v := Nat.pow_log_le_self 2 hv.ne'

/-- Feed the variable scale to the published finite CF inequalities. The
projection itself, including its correctness, is exactly CF's packs_clique. -/
theorem covered {l v K : ℕ} (hv : 0 < v) (hl : 64 ≤ l) (room : l ≤ cap v)
    (half : K = v / 2 ∨ K = (v + 1) / 2) {g : BooleanFunction l}
    (cert : LocalMonotoneCert ((l + 1) ^ 1) 3 g) :
    ∃ b, edgeCount v ≤ 2304 * l * b ∧ Packs (clique v K) b g := by
  let S := Fintype.card (Position (Nat.clog 2 l))
  let J := Fintype.card (Matching (Nat.clog 2 l))
  have fit : S ^ 5 ≤ v := capFits hv room
  obtain ⟨hs, he, hj⟩ := side_bounds (show 1 < l by omega)
  have big : 64 ≤ S := le_trans hl hs.le
  obtain ⟨space, ctrl⟩ := control_bounds (e := 1) (C := 3) big fit hj hs he (by omega)
  obtain ⟨a, _, data, top⟩ := group_count (by omega : 0 < S) space
  refine ⟨a * a * J, ?_, packs_clique (by omega : 0 < l) left right edge_injective
    crossed Position.color left_colors right_colors cert.pair cert.need cert.accepts_iff ?_ ?_⟩
  · have dens : S ^ 2 ≤ 4 * l * J := density (by omega)
    rw [edgeCount_eq_choose]
    calc
      v.choose 2 ≤ v ^ 2 := Nat.choose_le_pow _ _
      _ ≤ (24 * a * S) ^ 2 := Nat.pow_le_pow_left top _
      _ = (24 * a) ^ 2 * S ^ 2 := mul_pow _ _ _
      _ ≤ (24 * a) ^ 2 * (4 * l * J) := Nat.mul_le_mul_left _ dens
      _ = 2304 * l * (a * a * J) := by ring
  · have bound : 64 * S ≤ v := calc
      64 * S ≤ S * S := Nat.mul_le_mul_right S big
      _ = S ^ 2 := (sq _).symm
      _ ≤ S ^ 5 := Nat.pow_le_pow_right (by omega) (by decide)
      _ ≤ v := fit
    have parts : Fintype.card cert.Part ≤ l + 1 :=
      cert.card_part_le.trans_eq (pow_one (l + 1))
    change l < S at hs
    omega
  · have parts := cert.card_part_le
    have symbols := cert.card_alphabet_le
    apply Nat.add_le_of_le_sub (by omega)
    exact le_trans (by gcongr) ((Nat.add_le_add data ctrl).trans (by omega))

/-- One exponent constant and one onset across all graph sizes, NOT
budgets and charged sizes. The onset is in the chosen block length. -/
theorem uniform :
    ∃ c : ℕ, 0 < c ∧ ∀ᶠ l : ℕ in atTop, ∀ (v K q s : ℕ), 0 < v →
      l ≤ cap v → (K = v / 2 ∨ K = (v + 1) / 2) → 13824 * l * 2 ^ q ≤ edgeCount v →
      ∀ {ι : Type} [Fintype ι] (p : StdSimplex ℝ ι)
        (cir : ι → Circuit signature (edgeCount v) 1),
        (∀ i, (cir i).size ≤ s) →
        (∀ i, (cir i).program.cost notCost ≤ q) →
        (∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
          ((decide ((cir j).eval interpretation x 0 = clique v K x)).toNat : ℝ)) →
        2 ^ (l / c) < voteCost (edgeCount v) s q := by
  obtain ⟨c, hc, hard⟩ := matchingSeed_hard
  refine ⟨c, hc, ?_⟩
  filter_upwards [hard, eventually_ge_atTop 64] with l hl h64
  intro v K q s hv room half count ι _ p cir size neg good
  let cert := certificate l 1 one_ne_zero
  obtain ⟨b, coverage, packs⟩ := covered hv h64 room half cert
  have zero : matchingSeed l 0 = false := by
    by_contra! h
    have one : matchingSeed l 0 = true := by simpa using h
    have eq : matchingSeed l = fun _ => true :=
      funext fun x => Bool.eq_true_of_true_le (one ▸ cert.monotone fun _ => Bool.false_le _)
    apply hl
    rw [eq]
    exact (IsTest.const true).mono (Nat.two_pow_pos _)
  exact finite coverage packs zero hl p cir size neg good count (by omega)

#print axioms capFits
#print axioms covered
#print axioms uniform

/-- Pay both pairs of shared constants when bounding an initially free
size s after projection. The logarithm in the note is taken only afterwards. -/
theorem estimate {N q s : ℕ} (small : 2 ^ q ≤ N) :
    voteCost N (s + 4) q < 2 ^ 43 * N ^ 6 * (s + 1) := by
  let R := 64 * (N + 1) * 2 ^ 4 * 2 ^ q
  have p := lt_of_lt_of_le (Nat.two_pow_pos q) small
  obtain ⟨leR, leR'⟩ := sampleBounds small
  have x : s + 4 + q + 1 ≤ 6 * (N * (s + 1)) := by
    have hq := (Nat.lt_two_pow_self (n := q)).trans_le small
    have hs : s + 1 ≤ N * (s + 1) := Nat.le_mul_of_pos_left _ p
    have hn : N ≤ N * (s + 1) := Nat.le_mul_of_pos_right _ (Nat.succ_pos _)
    omega
  change R * (s + 4 + q + 1) + 40 * (R + 1) ^ 3 + 4 + 2 < _
  have h₁ := Nat.mul_le_mul_right (s + 1) (Nat.pow_le_pow_right p (show 3 ≤ 6 by decide))
  have h₂ : N ^ 6 ≤ N ^ 6 * (s + 1) := Nat.le_mul_of_pos_right _ (Nat.succ_pos _)
  have h₃ : 0 < N ^ 6 := Nat.pow_pos p
  calc
    _ ≤ 2048 * N ^ 2 * (6 * (N * (s + 1))) + 40 * (4096 * N ^ 2) ^ 3 + 4 + 2 := by
      gcongr
    _ = 12288 * (N ^ 3 * (s + 1)) + 2748779069440 * N ^ 6 + 6 := by ring
    _ < 2 ^ 43 * N ^ 6 * (s + 1) := by rw [Nat.mul_assoc (2 ^ 43)]; omega

/-- The integer form of (2) for the charged HALF-CLIQUE circuit, with
four gates reserved to cover the two translations of constants. -/
theorem sizeEquation :
    ∃ c : ℕ, 0 < c ∧ ∀ᶠ l : ℕ in atTop, ∀ (v K q s : ℕ), 0 < v →
      l ≤ cap v → (K = v / 2 ∨ K = (v + 1) / 2) → 13824 * l * 2 ^ q ≤ edgeCount v →
      ∀ {ι : Type} [Fintype ι] (p : StdSimplex ℝ ι)
        (cir : ι → Circuit signature (edgeCount v) 1),
        (∀ i, (cir i).size ≤ s + 4) →
        (∀ i, (cir i).program.cost notCost ≤ q) →
        (∀ x, (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
          ((decide ((cir j).eval interpretation x 0 = clique v K x)).toNat : ℝ)) →
        2 ^ (l / c) < 2 ^ 43 * edgeCount v ^ 6 * (s + 1) := by
  obtain ⟨c, hc, bound⟩ := uniform
  refine ⟨c, hc, ?_⟩
  filter_upwards [bound, eventually_gt_atTop 0] with l h hl
  intro v K q s hv fits half count ι _ p cir size neg good
  have small : 2 ^ q ≤ edgeCount v :=
    le_trans (Nat.le_mul_of_pos_left _ (by omega : 0 < 13824 * l)) count
  exact (h v K q (s + 4) hv fits half count p cir size neg good).trans (estimate small)

#print axioms estimate
#print axioms sizeEquation

end LowerDegree
