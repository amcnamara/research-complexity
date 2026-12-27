import Std.Tactic

/-!
The diagonal argument at one requirement, with an arbitrary number of visits.
A capped deterministic computation returns true iff it asserts absence in time.
Word codes are natural numbers with an abstract length. The machine semantics
are used only through locality and monotonicity of inclusive acceptance.
-/

namespace UniformClock

abbrev Answers := Nat → Bool

inductive Trial where
  | stop (absence : Bool)
  | ask (q : Nat) (yes no : Trial)

def Trial.run (a : Answers) : Trial → Bool
  | .stop result => result
  | .ask q y n => if a q then y.run a else n.run a

def Trial.path (a : Answers) : Trial → List Nat
  | .stop _ => []
  | .ask q y n => q :: (if a q then y.path a else n.path a)

theorem replay (t : Trial) (a b : Answers)
    (same : ∀ q ∈ t.path a, a q = b q) : t.run a = t.run b := by
  induction t with
  | stop => rfl
  | ask q y n iy ino =>
    have h := same q (by simp [Trial.path])
    cases ha : a q with
    | true =>
      simp [Trial.run, ← h, ha]
      exact iy (fun p hp => same p (by simp [Trial.path, ha, hp]))
    | false =>
      simp [Trial.run, ← h, ha]
      exact ino (fun p hp => same p (by simp [Trial.path, ha, hp]))

structure Model where
  size : Nat → Nat
  acc : Answers → Nat → Nat → Prop
  localAt : ∀ {a b : Answers} {i u : Nat},
    (∀ q, size q ≤ u → a q = b q) → (acc a i u ↔ acc b i u)
  mono : ∀ {a i u v}, u ≤ v → acc a i u → acc a i v

/-- A disagreement below the new raw length would force an earlier one. -/
theorem prefix_eq (S : Model) (lo hi : Answers) (m : Nat)
    (dep : ∀ q, S.size q < m → lo q ≠ hi q →
      ∃ i u, u < S.size q ∧ ¬(S.acc lo i u ↔ S.acc hi i u)) :
    ∀ q, S.size q < m → lo q = hi q := by
  suffices aux : ∀ l q, S.size q = l → l < m → lo q = hi q from
    fun q h => aux _ q rfl h
  intro l
  induction l using Nat.strongRecOn with
  | ind l ih =>
    intro q he hm
    apply Classical.byContradiction
    intro ne
    obtain ⟨i, u, hu, flip⟩ := dep q (by omega) ne
    exact flip (S.localAt (fun r hr => ih (S.size r) (by omega) r rfl (by omega)))

/-- Write x = 4w+2, so the base length is 4x. -/
theorem delayed {m x d T : Nat} (hm : 16 ≤ m) (hx : m ≤ 4*x)
    (cap : T ≤ m^(2*d)) : T < 4*x^(4*d+2) := by
  have xp : 0 < x := by omega
  have mx : m ≤ x^2 := by
    rw [Nat.pow_succ, Nat.pow_one]
    exact Nat.le_trans hx (Nat.mul_le_mul_right x (by omega))
  have upper := Nat.le_trans cap (Nat.pow_le_pow_left mx (2*d))
  rw [← Nat.pow_mul, show 2*(2*d) = 4*d by omega] at upper
  have h : T ≤ x^(4*d+2) :=
    Nat.le_trans upper (Nat.pow_le_pow_right xp (by omega))
  have : 0 < x^(4*d+2) := Nat.pow_pos xp
  omega

/-- An actual visit to an unmarked column. For an uncharged visit the
decision rule retains the marked world exactly on a timely assertion.
For a charge we record the selected changed summary with its answer in
source polarity. No cardinality bound on charges is assumed. -/
structure Visit (S : Model) (e : Nat) (final : Answers) where
  col : Nat
  m : Nat
  T : Nat
  d : Nat
  large : 16 ≤ m
  ordered : m ≤ T
  cap : T ≤ m^(2*d)
  lo : Answers
  hi : Answers
  dep : ∀ q, S.size q < m → lo q ≠ hi q →
    ∃ i u, u < S.size q ∧ ¬(S.acc lo i u ↔ S.acc hi i u)
  t : Trial
  paid : ∀ q ∈ t.path lo, S.size q ≤ T
  mark : Bool
  freeze : ∀ q, S.size q ≤ T → final q = (if mark then hi else lo) q
  charge : Option Nat
  free : charge = none → mark = t.run lo ∧
    (t.run lo = true → ∀ q ∈ t.path lo, lo q = hi q)
  witness : ∀ i, charge = some i →
    ∃ q u x, q ∈ t.path lo ∧ u < 4*x ∧ 4*x ≤ S.size q ∧
      (m ≤ 4*x → 4*x ≤ T → e ≤ i → 4*x^(4*d+2) ≤ S.size q) ∧
      ¬(S.acc lo i u ↔ S.acc hi i u) ∧ S.acc (if mark then hi else lo) i u

variable {S : Model} {e : Nat} {final : Answers}

theorem uncharged (v : Visit S e final)
    (sound : v.t.run final = true → v.mark = false)
    (h : v.charge = none) : v.mark = false ∧ v.t.run final = false := by
  obtain ⟨hm, agree⟩ := v.free h
  have eq : v.t.run v.lo = v.t.run final := by
    apply replay
    intro q hq
    rw [v.freeze q (v.paid q hq), hm]
    split
    · exact agree (by assumption) q hq
    · rfl
  have late : v.t.run final = false := by
    apply Bool.eq_false_iff.mpr
    intro a
    have := sound a
    rw [hm, eq, a] at this
    contradiction
  exact ⟨hm.trans (eq.trans late), late⟩

/-- Any charged source has index below e. It accepts by T in the
final oracle but has no acceptance there strictly before m. -/
theorem charge_interval (v : Visit S e final) {i : Nat}
    (h : v.charge = some i) :
    i < e ∧ S.acc final i v.T ∧ ∀ k, k < v.m → ¬ S.acc final i k := by
  obtain ⟨q, u, x, probe, up, base, shift, flip, picked⟩ := v.witness i h
  have small := prefix_eq S v.lo v.hi v.m v.dep
  have size := v.paid q probe
  have visible : v.m ≤ u := by
    apply Nat.le_of_not_gt
    intro hlt
    exact flip (S.localAt (fun r hr => small r (by omega)))
  have idx : i < e := by
    apply Nat.lt_of_not_ge
    intro hbig
    have h1 := shift (by omega) (by omega) hbig
    have h2 := delayed (x := x) v.large (by omega) v.cap
    omega
  have same : S.acc final i u ↔ S.acc (if v.mark then v.hi else v.lo) i u :=
    S.localAt (fun r hr => v.freeze r (by omega))
  refine ⟨idx, S.mono (by omega : u ≤ v.T) (same.mpr picked), ?_⟩
  intro k hk earlier
  have low : S.acc final i k ↔ S.acc v.lo i k := by
    apply S.localAt
    intro r hr
    rw [v.freeze r (by omega)]
    split
    · exact (small r (by omega)).symm
    · rfl
  have both : S.acc v.lo i k ↔ S.acc v.hi i k :=
    S.localAt (fun r hr => small r (by omega))
  have ku : k ≤ u := by omega
  exact flip ⟨fun _ => S.mono ku (both.mp (low.mp earlier)),
              fun _ => S.mono ku (low.mp earlier)⟩

/-- A repeated charge would put the old permanent acceptance below a
new interval where its source cannot have accepted. -/
theorem distinct_charge (v z : Visit S e final) {i : Nat}
    (before : v.T < z.m) (h : v.charge = some i) (hz : z.charge = some i) : False :=
  (charge_interval z hz).2.2 v.T before (charge_interval v h).2.1

/-- Elementary finite counting without a finiteness assumption on the
set of all visits. -/
theorem count_labels (n : Nat) (pool : List Nat) (f : Nat → Nat)
    (mem : ∀ r, r < n → f r ∈ pool)
    (inj : ∀ r s, r < n → s < n → f r = f s → r = s) :
    n ≤ pool.length := by
  induction n generalizing pool with
  | zero => omega
  | succ n ih =>
    have last := mem n (by omega)
    have inTail : ∀ r, r < n → f r ∈ pool.erase (f n) := by
      intro r hr
      have ne : f r ≠ f n := fun h => Nat.ne_of_lt hr (inj r n (by omega) (by omega) h)
      exact (List.mem_erase_of_ne ne).mpr (mem r (by omega))
    have le := ih _ inTail (fun r s hr hs => inj r s (by omega) (by omega))
    rw [List.length_erase_of_mem last] at le
    have : pool.length ≠ 0 := by
      intro h
      rw [List.length_eq_zero_iff.mp h] at last
      contradiction
    omega

/-- Across the whole run some column receives no charge. It remains
unmarked and never obtains an in-budget absence assertion. The schedule
in the construction visits each still unmarked column once per round. -/
theorem surviving_column {α : Type} (V : α → Visit S e final)
    (disjoint : ∀ a b, (V a).col ≠ (V b).col →
      (V a).T < (V b).m ∨ (V b).T < (V a).m)
    (sound : ∀ a, (V a).t.run final = true → (V a).mark = false) :
    ∃ r, r < e+1 ∧ ∀ a, (V a).col = r →
      (V a).charge = none ∧ (V a).mark = false ∧ (V a).t.run final = false := by
  have fresh : ∃ r, r < e+1 ∧ ∀ a, (V a).col = r → (V a).charge = none := by
    apply Classical.byContradiction
    intro bad
    have choose : ∀ r : Nat, ∃ i, r < e+1 →
        ∃ a, (V a).col = r ∧ (V a).charge = some i := by
      intro r
      by_cases hr : r < e+1
      · apply Classical.byContradiction
        intro never
        apply bad
        refine ⟨r, hr, ?_⟩
        intro a ha
        cases h : (V a).charge with
        | none => rfl
        | some i => exact False.elim (never ⟨i, fun _ => ⟨a, ha, h⟩⟩)
      · exact ⟨0, fun h => False.elim (hr h)⟩
    obtain ⟨f, hf⟩ := Classical.skolem.mp choose
    have mem : ∀ r, r < e+1 → f r ∈ List.range e := by
      intro r hr
      obtain ⟨a, _, ha⟩ := hf r hr
      exact List.mem_range.mpr (charge_interval (V a) ha).1
    have inj : ∀ r s, r < e+1 → s < e+1 → f r = f s → r = s := by
      intro r s hr hs eq
      obtain ⟨a, ra, ha⟩ := hf r hr
      obtain ⟨b, sb, hb⟩ := hf s hs
      rw [eq] at ha
      apply Classical.byContradiction
      intro neq
      rcases disjoint a b (by omega) with less | more
      · exact distinct_charge _ _ less ha hb
      · exact distinct_charge _ _ more hb ha
    have := count_labels _ _ _ mem inj
    rw [List.length_range] at this
    omega
  obtain ⟨r, hr, hr'⟩ := fresh
  exact ⟨r, hr, fun a ha => ⟨hr' a ha, uncharged (V a) (sound a) (hr' a ha)⟩⟩

/-- Arbitrary multipliers and starting points cannot absorb one extra
power along an unbounded sequence on one fixed source. -/
theorem exceeds_eventual (cost : Nat → Nat) (width degree : Nat)
    (late : ∀ k, ∃ n, k ≤ n ∧ (n+2+width)^(degree+1) < cost n) :
    ∀ C N, ∃ n, N ≤ n ∧ C * (n+2+width)^degree < cost n := by
  intro C N
  obtain ⟨n, big, h⟩ := late (C+N)
  rw [Nat.pow_succ, Nat.mul_comm] at h
  exact ⟨n, by omega,
    Nat.lt_of_le_of_lt (Nat.mul_le_mul_right _ (by omega : C ≤ n+2+width)) h⟩

end UniformClock

#print axioms UniformClock.replay
#print axioms UniformClock.prefix_eq
#print axioms UniformClock.delayed
#print axioms UniformClock.surviving_column
#print axioms UniformClock.exceeds_eventual
