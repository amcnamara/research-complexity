import Interval

/-!
Independent gate account for the K3 transfer. The ordered-cut lists from
every seed and the graph are concatenated. One cardinality decoder supplies
all complements. It works for arbitrary bits, without any sorting promise.
The gate rules and decoder come from sim-check-intervals/Interval.lean at
3d7a447baf23e513efaeadef4132cf9cdee1e655. Use check-lean.sh from the root.
-/
open Interval

namespace Transfer
variable {X : Type} {A : Store X}

/-- Ceiling of a positive numerator divided by a positive width. -/
def bands (x d : Nat) := (x - 1) / d + 1

theorem slots {j m d r : Nat} (hj : 0 < j) (hm : 0 < m)
    (hd : 0 < d) (hr : 0 < r) :
    j * (bands m d - 1) + (r - 1) + 1 ≤ r + bands (j * m) d - 1 := by
  have h : (m - 1) / d * d < m := by
    have := Nat.div_mul_le_self (m - 1) d
    omega
  have strict := Nat.mul_lt_mul_of_pos_left h hj
  rw [← Nat.mul_assoc] at strict
  have rounded : j * ((m - 1) / d) ≤ (j * m - 1) / d :=
    (Nat.le_div_iff_mul_le hd).mpr (by omega)
  unfold bands
  simp only [Nat.add_sub_cancel]
  omega

def remove (bits : Nat → Wire X) (i j : Nat) : Wire X :=
  if j = i then fun _ => False else bits j

open Classical in
theorem removeWeight (bits : Nat → Wire X) (i n : Nat) (x : X) :
    weight bits n x =
      weight (remove bits i) n x + if i < n ∧ bits i x then 1 else 0 := by
  induction n with
  | zero => simp [weight]
  | succ n ih =>
    rw [weight, weight, ih]
    by_cases e : n = i
    · subst n
      simp [remove]
    · have eq : i < n + 1 ↔ i < n := by omega
      simp only [remove, if_neg e, eq]
      omega

def perWire (n : Nat) := n * (n + 1) + (n + 1) + n
def cost (n : Nat) := n * (n + 1) + 3 * n + n * perWire n

/-- Once the total is decoded, a positive circuit recovers any one complement. -/
theorem recoverOne (bits : Nat → Wire X) (n i : Nat) (hi : i < n)
    (one : A (fun _ => True)) (zero : A (fun _ => False))
    (hb : ∀ j < n, A (bits j))
    (flags : ∀ t < n + 1, A (mask (fun _ => True) (weight bits n) t)) :
    ∃ B, Build A B (perWire n) 0 ∧ B (fun x => ¬ bits i x) := by
  have available (j : Nat) (hj : j < n) : A (remove bits i j) := by
    unfold remove
    split
    · exact zero
    · exact hb j hj
  obtain ⟨B, b, ge⟩ := thresholds (remove bits i) n one zero available
  let term := fun t x => mask (fun _ => True) (weight bits n) t x ∧
    t ≤ weight (remove bits i) n x
  obtain ⟨C, c, hc⟩ := parallel (A := B) term (n + 1) fun t ht =>
    ⟨_, .andG (b.keep (flags t ht)) (ge t), .inr rfl⟩
  obtain ⟨D, d, out⟩ := anyGate term (Nat.succ_pos n) hc
  have eq : (fun x => ∃ t < n + 1, term t x) = (fun x => ¬ bits i x) := by
    funext x
    apply propext
    have hw := removeWeight bits i n x
    constructor
    · rintro ⟨t, _, ⟨_, e⟩, le⟩ yes
      simp [hi, yes] at hw
      omega
    · intro no
      simp [no] at hw
      exact ⟨_, Nat.lt_succ_of_le (weightBound bits n x), ⟨trivial, rfl⟩, Nat.le_of_eq hw⟩
  rw [eq] at out
  exact ⟨_, (b.seq c).seq d, out⟩

theorem invert (bits : Nat → Wire X) (n h : Nat) (fits : n + 1 ≤ 2 ^ h)
    (one : A (fun _ => True)) (zero : A (fun _ => False))
    (hb : ∀ j < n, A (bits j)) :
    ∃ B p, Build A B (cost n) p ∧ p ≤ h ∧ ∀ i < n, B (fun x => ¬ bits i x) := by
  obtain ⟨B, b, ge⟩ := thresholds bits n one zero hb
  obtain ⟨C, p, c, hp, flags⟩ := decode (fun _ => True) (b.keep one) h (weight bits n)
    (Nat.succ_pos n) fits (fun x => Nat.lt_succ_of_le (weightBound bits n x))
    (fun i _ _ => ge i)
  have keep := (b.seq c).keep
  obtain ⟨D, d, all⟩ := batch (A := C) (fun i x => ¬ bits i x) (fun _ => perWire n) n
    fun i hi => recoverOne bits n i hi (keep one) (keep zero)
      (fun j hj => keep (hb j hj)) flags
  have sum (m a : Nat) : total (fun _ => a) m = m * a := by
    induction m with
    | zero => simp [total]
    | succ m ih => rw [total, ih, Nat.succ_mul]
  rw [sum] at d
  exact ⟨D, p, by simpa [cost] using (b.seq c).seq d, hp, all⟩

#print axioms slots
#print axioms invert

/- A frozen copy keeps a candidate if all the NOT inputs designated one
   evaluate to one. The largest surviving candidate is the actual transcript.
   The valid set U records agreement on earlier bits. It is a proof hypothesis,
   not a free circuit wire. -/
def Matches (U : Wire X) (src dst : Store X) : Prop :=
  ∀ ⦃u⦄, src u → ∃ v, dst v ∧ ∀ x, U x → (v x ↔ u x)

def Frozen (src dst : Store X) (s p : Nat) : Prop :=
  ∃ rank : X → Nat, (∀ x, rank x < 2 ^ p) ∧
    ∀ j, j < 2 ^ p → ∀ (U : Wire X) (C : Store X) (live : Wire X),
      C (fun _ => True) → C (fun _ => False) → C live → (∀ x, U x → live x) →
      Matches U src C →
      ∃ D flag, Build C D s 0 ∧ D flag ∧
        (∀ x, flag x → live x) ∧
        (∀ x, U x → rank x = j → flag x) ∧
        (∀ x, U x → flag x → j ≤ rank x) ∧
        Matches (fun x => U x ∧ rank x = j) dst D

variable {B C : Store X} {u v : Wire X} {s t p q : Nat}

theorem freezeAnd (hu : A u) (hv : A v) :
    Frozen A (put A (fun x => u x ∧ v x)) 1 0 := by
  refine ⟨fun _ => 0, fun _ => by simp, ?_⟩
  intro j hj U C live _ _ hl valid sim
  have j0 : j = 0 := by simpa using hj
  obtain ⟨u', bu, eu⟩ := sim hu
  obtain ⟨v', bv, ev⟩ := sim hv
  have g := Build.andG bu bv
  refine ⟨_, live, g, g.keep hl, fun _ h => h, fun x h _ => valid x h,
    fun _ _ _ => Nat.le_of_eq j0, ?_⟩
  rintro _ (ha | rfl)
  · obtain ⟨w, hw, ew⟩ := sim ha
    exact ⟨w, g.keep hw, fun x h => ew x h.1⟩
  exact ⟨_, .inr rfl, fun x h => and_congr (eu x h.1) (ev x h.1)⟩

theorem freezeOr (hu : A u) (hv : A v) :
    Frozen A (put A (fun x => u x ∨ v x)) 1 0 := by
  refine ⟨fun _ => 0, fun _ => by simp, ?_⟩
  intro j hj U C live _ _ hl valid sim
  have j0 : j = 0 := by simpa using hj
  obtain ⟨u', bu, eu⟩ := sim hu
  obtain ⟨v', bv, ev⟩ := sim hv
  have g := Build.orG bu bv
  refine ⟨_, live, g, g.keep hl, fun _ h => h, fun x h _ => valid x h,
    fun _ _ _ => Nat.le_of_eq j0, ?_⟩
  rintro _ (ha | rfl)
  · obtain ⟨w, hw, ew⟩ := sim ha
    exact ⟨w, g.keep hw, fun x h => ew x h.1⟩
  exact ⟨_, .inr rfl, fun x h => or_congr (eu x h.1) (ev x h.1)⟩

theorem freezeNot (hu : A u) :
    Frozen A (put A (fun x => ¬ u x)) 1 1 := by
  classical
  refine ⟨fun x => if u x then 1 else 0, fun x => by dsimp only; split <;> decide, ?_⟩
  intro j hj U C live one zero hl valid sim
  obtain ⟨v, bv, ev⟩ := sim hu
  let test := if j = 0 then fun _ : X => True else v
  let out := if j = 0 then fun _ : X => True else fun _ => False
  have ct : C test := by unfold test; split <;> assumption
  have co : C out := by unfold out; split <;> assumption
  have g := Build.andG hl ct
  refine ⟨_, _, g, .inr rfl, fun _ h => h.1, ?_, ?_, ?_⟩
  · intro x hx e
    refine ⟨valid x hx, ?_⟩
    by_cases h : u x
    · simp [test, ← e, ev x hx, h]
    · simp [h] at e
      simp [test, ← e]
  · rintro x hx ⟨_, ht⟩
    by_cases h : u x
    · simp [h]; omega
    · by_cases z : j = 0
      · simp [z]
      · simp [test, z, ev x hx, h] at ht
  · rintro _ (ha | rfl)
    · obtain ⟨w, hw, ew⟩ := sim ha
      exact ⟨w, g.keep hw, fun x h => ew x h.1⟩
    refine ⟨out, g.keep co, ?_⟩
    rintro x ⟨_, eq⟩
    by_cases h : u x <;> simp [out, ← eq, h]

private theorem earlier {a b z base : Nat} (lt : a < b) (hz : z < base) :
    a * base + z < b * base := by
  have h := Nat.mul_le_mul_right base (show a + 1 ≤ b from lt)
  rw [Nat.succ_mul] at h
  omega

/-- Lexicographic composition. After a disagreement on a zero bit the
    remaining frozen gates can behave arbitrarily without affecting safety. -/
theorem freezeSeq (f : Frozen A B s p) (g : Frozen B C t q) :
    Frozen A C (s + t) (p + q) := by
  obtain ⟨a, ha, fa⟩ := f
  obtain ⟨b, hb, fb⟩ := g
  refine ⟨fun x => a x * 2 ^ q + b x, fun x => ?_, ?_⟩
  · rw [Nat.pow_add]
    exact earlier (ha x) (hb x)
  intro j hj U D live one zero hl valid sim
  have positive : 0 < 2 ^ q := Nat.pow_pos (by decide)
  let i := j / 2 ^ q
  let k := j % 2 ^ q
  rw [Nat.pow_add] at hj
  have hi : i < 2 ^ p := (Nat.div_lt_iff_lt_mul positive).mpr hj
  have hk : k < 2 ^ q := Nat.mod_lt _ positive
  have join : i * 2 ^ q + k = j := by
    rw [Nat.mul_comm]
    exact Nat.div_add_mod j _
  have parts (x : X) (hit : a x * 2 ^ q + b x = j) : a x = i ∧ b x = k := by
    have eq : a x = i := by
      by_cases lt : a x < i
      · have := earlier lt (hb x)
        omega
      by_cases gt : i < a x
      · have := earlier gt hk
        omega
      omega
    rw [eq] at hit
    exact ⟨eq, by omega⟩
  obtain ⟨E, m, e, he, down, yes, safe, next⟩ :=
    fa i hi U D live one zero hl valid sim
  obtain ⟨F, o, f, hf, down', yes', safe', next'⟩ :=
    fb k hk (fun x => U x ∧ a x = i) E m (e.keep one) (e.keep zero) he
      (fun x h => yes x h.1 h.2) next
  refine ⟨F, o, e.seq f, hf, fun x h => down x (down' x h), ?_, ?_, ?_⟩
  · intro x hx eq
    obtain ⟨l, r⟩ := parts x eq
    exact yes' x ⟨hx, l⟩ r
  · intro x hx ho
    have le := safe x hx (down' x ho)
    dsimp only
    rcases Nat.lt_or_eq_of_le le with lt | eq
    · have := earlier lt hk
      omega
    · have := safe' x ⟨hx, eq.symm⟩ ho
      rw [eq] at join
      omega
  · intro w hw
    obtain ⟨w', hw', agree⟩ := next' hw
    exact ⟨w', hw', fun x h => agree x ⟨⟨h.1, (parts x h.2).1⟩, (parts x h.2).2⟩⟩

theorem freeze (c : Build A B s p) : Frozen A B s p := by
  induction c with
  | skip =>
    refine ⟨fun _ => 0, fun _ => by simp, ?_⟩
    intro j hj U C live _ _ hl valid sim
    have j0 : j = 0 := by simpa using hj
    refine ⟨C, live, .skip, hl, fun _ h => h, fun x h _ => valid x h,
      fun _ _ _ => Nat.le_of_eq j0, ?_⟩
    intro w hw
    obtain ⟨w', hw', h⟩ := sim hw
    exact ⟨w', hw', fun x hx => h x hx.1⟩
  | andG hu hv => exact freezeAnd hu hv
  | orG hu hv => exact freezeOr hu hv
  | notG hu => exact freezeNot hu
  | seq _ _ ih₁ ih₂ => exact freezeSeq ih₁ ih₂

/-- For a proposed transcript one positive copy of the source supplies both
    the test and the answer, with the original size. -/
theorem candidates (c : Build A B s p) (answer : B u)
    (one : A (fun _ => True)) (zero : A (fun _ => False)) :
    ∃ r : X → Nat, (∀ x, r x < 2 ^ p) ∧
      ∀ j < 2 ^ p, ∃ D keep value, Build A D s 0 ∧ D keep ∧ D value ∧
        (∀ x, r x = j → keep x ∧ (value x ↔ u x)) ∧
        (∀ x, keep x → j ≤ r x) := by
  obtain ⟨r, hr, sim⟩ := freeze c
  refine ⟨r, hr, ?_⟩
  intro j hj
  obtain ⟨D, keep, d, hd, _, yes, safe, out⟩ :=
    sim j hj (fun _ => True) A (fun _ => True) one zero one (fun _ h => h)
      (fun w hw => ⟨w, hw, fun _ _ => Iff.rfl⟩)
  obtain ⟨value, hv, agree⟩ := out answer
  exact ⟨D, keep, value, d, hd, hv, fun x h => ⟨yes x trivial h, agree x ⟨trivial, h⟩⟩,
    fun x => safe x trivial⟩

#print axioms candidates

def Row (D : Store X) (r : X → Nat) (answer : Wire X) (j : Nat) : Prop :=
  ∃ keep value, D keep ∧ D value ∧
    (∀ x, r x = j → keep x ∧ (value x ↔ answer x)) ∧
    (∀ x, keep x → j ≤ r x)

theorem Row.lift {r : X → Nat} {j : Nat} (h : Row A r u j) (le : Sub A B) :
    Row B r u j := by
  obtain ⟨k, v, hk, hv, rest⟩ := h
  exact ⟨k, v, le hk, le hv, rest⟩

theorem gather (r : X → Nat) (n : Nat)
    (make : ∀ j < n, ∃ D, Build A D s 0 ∧ Row D r u j) :
    ∃ B, Build A B (n * s) 0 ∧ ∀ j < n, Row B r u j := by
  induction n with
  | zero => exact ⟨A, by rw [Nat.zero_mul]; exact .skip, by simp⟩
  | succ n ih =>
    obtain ⟨B, b, rows⟩ := ih fun j hj => make j (by omega)
    obtain ⟨C, c, last⟩ := make n (by omega)
    obtain ⟨D, d, keep⟩ := c.lift b.keep
    rw [Nat.succ_mul]
    refine ⟨D, b.seq d, fun j hj => ?_⟩
    by_cases e : j = n
    · subst j; exact last.lift keep
    exact (rows j (by omega)).lift d.keep

/-- One extra OR per candidate supplies all suffix cuts, attained or not. -/
theorem suffixCuts {r : X → Nat} {R : Nat} (zero : A (fun _ => False))
    (bound : ∀ x, r x < R) (rows : ∀ j < R, Row A r u j)
    (n : Nat) (hn : n ≤ R) :
    ∃ D, Build A D n 0 ∧ ∀ j, R ≤ j + n → j ≤ R → D (fun x => j ≤ r x) := by
  induction n with
  | zero =>
    refine ⟨A, .skip, fun j hj _ => ?_⟩
    have eq : (fun x => j ≤ r x) = (fun _ => False) := by
      funext x
      have := bound x
      exact propext (iff_false_intro (by omega))
    rwa [eq]
  | succ n ih =>
    obtain ⟨B, b, cuts⟩ := ih (by omega)
    let k := R - (n + 1)
    obtain ⟨flag, _, hf, _, hit, safe⟩ := rows k (by omega)
    have g := Build.orG (b.keep hf) (cuts (k + 1) (by omega) (by omega))
    refine ⟨_, b.seq g, fun j hj le => ?_⟩
    by_cases e : j = k
    · subst j
      refine .inr ?_
      funext x
      apply propext
      constructor
      · intro lo
        rcases Nat.lt_or_eq_of_le lo with lt | eq
        · exact .inr lt
        exact .inl (hit x eq.symm).1
      · rintro (h | h)
        · exact safe x h
        omega
    exact g.keep (cuts j (by omega) le)

theorem graphTable (c : Build A B s p) (answer : B u)
    (one : A (fun _ => True)) (zero : A (fun _ => False)) :
    ∃ D, ∃ r : X → Nat, Build A D (2 ^ p * s + 2 ^ p) 0 ∧ (∀ x, r x < 2 ^ p) ∧
      (∀ j ≤ 2 ^ p, D (fun x => j ≤ r x)) ∧
      ∀ j < 2 ^ p, ∃ v, D v ∧ ∀ x, r x = j → (v x ↔ u x) := by
  obtain ⟨r, hr, make⟩ := candidates c answer one zero
  have ready : ∀ j < 2 ^ p, ∃ D, Build A D s 0 ∧ Row D r u j := by
    intro j hj
    obtain ⟨D, k, v, d, row⟩ := make j hj
    exact ⟨D, d, k, v, row⟩
  obtain ⟨C, g, rows⟩ := gather r _ ready
  obtain ⟨D, d, tests⟩ := suffixCuts (g.keep zero) hr rows _ (Nat.le_refl _)
  refine ⟨D, r, g.seq d, hr, fun j hj => tests j (by omega) hj, ?_⟩
  intro j hj
  obtain ⟨_, v, _, hv, hit, _⟩ := rows j hj
  exact ⟨v, d.keep hv, fun x hx => (hit x hx).2⟩

/-- Alternative replacement for a negative literal. The recursive band uses
    the restriction with the variable forced to one. Only the indicated
    directions are needed on true and false inputs, respectively. -/
theorem upperReplacement {a e t : Nat} {v₀ v₁ z : Prop} (inc : v₀ → v₁)
    (child : a ≤ t → t < e → (z ↔ v₁)) :
    let rep := a ≤ t ∧ (e ≤ t ∨ z)
    (a ≤ t → t ≤ e → v₀ → rep) ∧
    (a ≤ t + 1 → t + 1 ≤ e → rep → v₁) := by
  dsimp only
  constructor
  · intro lo _ yes
    refine ⟨lo, ?_⟩
    by_cases atEnd : e ≤ t
    · exact .inl atEnd
    exact .inr ((child lo (by omega)).mpr (inc yes))
  · rintro _ hi ⟨lo, endOrZ⟩
    exact (child lo (by omega)).mp (endOrZ.resolve_left (by omega))

#print axioms graphTable
#print axioms upperReplacement

end Transfer
