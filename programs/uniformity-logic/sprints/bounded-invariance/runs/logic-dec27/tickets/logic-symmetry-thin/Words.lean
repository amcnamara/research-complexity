import Std

namespace Thin

variable {A V : Type}

-- The alphabet lists fixed letters and certified roots without duplicates.
def words (alphabet : List A) : Nat → List (List A)
  | 0 => [[]]
  | k+1 => alphabet.flatMap (fun a => (words alphabet k).map (List.cons a))

private theorem sizes (xs : List A) (ws : List (List A)) :
    (xs.flatMap (fun a => ws.map (List.cons a))).length = xs.length * ws.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.flatMap_cons, List.length_append, List.length_map, ih, List.length_cons,
        Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem number (alphabet : List A) (d : Nat) :
    (words alphabet d).length = alphabet.length^d := by
  induction d with
  | zero => simp [words]
  | succ d ih => rw [words, sizes, ih, Nat.pow_succ, Nat.mul_comm]

theorem distinct (alphabet : List A) (nd : alphabet.Nodup) (d : Nat) :
    (words alphabet d).Nodup := by
  induction d with
  | zero => simp [words]
  | succ d ih =>
    rw [words]
    apply List.pairwise_flatMap.mpr
    constructor
    · intro a _
      apply List.pairwise_map.mpr
      apply List.Pairwise.imp _ ih
      intro x y ne eq
      exact ne (List.cons.inj eq).2
    · apply List.Pairwise.imp _ nd
      intro a b ne u hu v hv
      obtain ⟨x, _, rfl⟩ := List.mem_map.mp hu
      obtain ⟨y, _, rfl⟩ := List.mem_map.mp hv
      intro eq
      exact ne (List.cons.inj eq).1

-- The finite reservation argument is adapted from logic-symmetry-quarter,
-- Products.reserve. An arbitrary number of representatives may be offered.
def Covers (ds : List A) (vs : List V) (rep : A → V → Prop) :=
  ∀ x ∈ ds, ∃ v ∈ vs, rep x v

def Apart (ds : List A) (rep : A → V → Prop) :=
  ∀ x ∈ ds, ∀ y ∈ ds, ∀ v, rep x v → rep y v → x = y

theorem reserve {ds : List A} {vs : List V} {rep : A → V → Prop}
    (nd : ds.Nodup) (ok : Covers ds vs rep) (sep : Apart ds rep) :
    ds.length ≤ vs.length := by
  classical
  induction ds generalizing vs with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨v, hv, xv⟩ := ok x (by simp)
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
    have smaller : Covers xs (vs.erase v) rep := by
      intro y hy
      obtain ⟨u, hu, yu⟩ := ok y (by simp [hy])
      have neq : u ≠ v := by
        rintro rfl
        have eq := sep y (by simp [hy]) x (by simp) _ yu xv
        exact fresh (eq ▸ hy)
      exact ⟨u, (List.mem_erase_of_ne neq).mpr hu, yu⟩
    have tail : Apart xs rep :=
      fun i hi j hj => sep i (by simp [hi]) j (by simp [hj])
    have h := ih rest smaller tail
    rw [List.length_erase_of_mem hv] at h
    obtain ⟨s, t, rfl⟩ := List.mem_iff_append.mp hv
    simp only [List.length_append, List.length_cons] at h ⊢
    omega

-- Uncovered vertices include vertices in any uncertified rank-one group.
theorem noSurplus {ds : List A} {vs : List V} {rep : A → V → Prop}
    (nd : ds.Nodup) (ok : Covers ds vs rep) (sep : Apart ds rep)
    (tight : ds.length = vs.length) :
    ∀ v ∈ vs, ∃ x ∈ ds, rep x v := by
  classical
  intro v hv
  apply Classical.byContradiction
  intro missing
  have reduced : Covers ds (vs.erase v) rep := by
    intro i hi
    obtain ⟨u, hu, iu⟩ := ok i hi
    have ne : u ≠ v := fun e => missing ⟨i, hi, e ▸ iu⟩
    exact ⟨u, (List.mem_erase_of_ne ne).mpr hu, iu⟩
  have h := reserve nd reduced sep
  rw [List.length_erase_of_mem hv] at h
  obtain ⟨s, t, rfl⟩ := List.mem_iff_append.mp hv
  simp only [List.length_append, List.length_cons] at h tight
  omega

-- code v i a means the ith coordinate of v reads a. Use none outside
-- the word. No totality at a defective vertex is assumed.
def Realizes (code : V → Nat → Option A → Prop) (w : List A) (v : V) :=
  ∀ i, code v i w[i]?

def Own (code : V → Nat → Option A → Prop) :=
  ∀ v i a b, code v i a → code v i b → a = b

theorem separate (ds : List (List A)) {code : V → Nat → Option A → Prop}
    (own : Own code) : Apart ds (Realizes code) := by
  intro x _ y _ v hx hy
  exact List.ext_getElem? (fun i => own v i _ _ (hx i) (hy i))

-- Replacing the last variable by a fixed letter gives a predecessor.
-- Every representative of the predecessor can be extended at this letter.
-- At all other coordinates the edge must preserve the earlier incidences.
structure Rules (ds : List (List A)) (vs : List V) (code : V → Nat → Option A → Prop)
    (rank : List A → Nat) : Prop where
  seed : ∀ w ∈ ds, rank w ≤ 1 → ∃ v ∈ vs, Realizes code w v
  step : ∀ w ∈ ds, 1 < rank w →
    ∃ p ∈ ds, rank p < rank w ∧ ∃ j : Nat,
      (∀ i : Nat, i ≠ j → p[i]? = w[i]?) ∧
      ∃ link : V → V → Prop,
        (∀ v ∈ vs, Realizes code p v → ∃ u ∈ vs, link v u ∧ code u j w[j]?) ∧
        (∀ v ∈ vs, ∀ u ∈ vs, link v u →
          ∀ i : Nat, i ≠ j → code v i p[i]? → code u i p[i]?)

theorem expansion {ds : List (List A)} {vs : List V}
    {code : V → Nat → Option A → Prop} {rank : List A → Nat}
    (rules : Rules ds vs code rank) :
    Covers ds vs (Realizes code) := by
  have aux (k : Nat) (w : List A) (hw : w ∈ ds) (r : rank w ≤ k) :
      ∃ v ∈ vs, Realizes code w v := by
    induction k generalizing w with
    | zero => exact rules.seed w hw (by omega)
    | succ k ih =>
      by_cases low : rank w ≤ 1
      · exact rules.seed w hw low
      obtain ⟨p, hp, lt, j, common, link, grow, copy⟩ := rules.step w hw (by omega)
      obtain ⟨v, hv, reads⟩ := ih p hp (by omega)
      obtain ⟨u, hu, edge, entry⟩ := grow v hv reads
      refine ⟨u, hu, ?_⟩
      intro i
      by_cases eq : i = j
      · exact eq.symm ▸ entry
      rw [← common i eq]
      exact copy v hv u hu edge i eq (reads i)
  exact fun w hw => aux (rank w) w hw (Nat.le_refl _)

-- Literal ceil(n^(a/d)) required on both sides, by integer powers.
def Pass (a d n b : Nat) : Prop := n^a ≤ b^d ∧ n^a ≤ (n-b)^d

theorem cutoff (a d m n b : Nat) (ha : 0 < a) (hd : a < d) (hm : 2 ≤ m)
    (size : m^d ≤ n) (votes : b ≤ m^a) :
    Pass a d n b ↔ n = m^d ∧ b = m^a := by
  have swap : (m^d)^a = (m^a)^d := by
    rw [← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm d a]
  constructor
  · rintro ⟨h, _⟩
    have hi := Nat.pow_le_pow_left votes d
    have lo := Nat.pow_le_pow_left size a
    constructor
    · by_cases ne : m^d < n
      · have := Nat.pow_lt_pow_left ne (Nat.ne_of_gt ha)
        omega
      · omega
    · by_cases ne : b < m^a
      · have := Nat.pow_lt_pow_left ne (show d ≠ 0 by omega)
        omega
      · omega
  · rintro ⟨rfl, rfl⟩
    have room := Nat.pow_le_pow_right (by omega : m > 0) (show a+1 ≤ d by omega)
    rw [Nat.pow_succ] at room
    have := Nat.mul_le_mul_left (m^a) hm
    rw [Nat.mul_two] at this
    rw [Pass, swap]
    exact ⟨Nat.le_refl _, Nat.pow_le_pow_left (by omega) _⟩

theorem audit (alphabet : List A) (allV yesV : List V)
    (code : V → Nat → Option A → Prop) (rank : List A → Nat)
    (vote : V → List A → Prop) (a d : Nat)
    (ha : 0 < a) (hd : a < d) (hm : 2 ≤ alphabet.length)
    (letters : alphabet.Nodup) (voters : yesV.Nodup)
    (own : Own code) (rules : Rules (words alphabet d) allV code rank)
    (named : Covers yesV (words alphabet a) vote) (unique : Apart yesV vote) :
    (Pass a d allV.length yesV.length ↔
      allV.length = alphabet.length^d ∧ yesV.length = alphabet.length^a) ∧
    (Pass a d allV.length yesV.length →
      ∀ v ∈ allV, ∃ w ∈ words alphabet d, Realizes code w v) := by
  have nd := distinct alphabet letters d
  have cover := expansion rules
  have sep := separate (words alphabet d) own
  have size := reserve nd cover sep
  have cap := reserve voters named unique
  rw [number] at size cap
  have exactTest := cutoff a d alphabet.length allV.length yesV.length ha hd hm size cap
  refine ⟨exactTest, ?_⟩
  intro hit
  apply noSurplus nd cover sep
  rw [number, (exactTest.mp hit).1]

#print axioms number
#print axioms distinct
#print axioms expansion
#print axioms cutoff
#print axioms audit
end Thin
