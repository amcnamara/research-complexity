import Std

/-!
The store is the set of Boolean functions already on wires. The three gate
rules read from the store and add just their own output. Sequencing keeps
every earlier wire, so a shared NOT is paid only at its introduction.
-/
namespace Interval

abbrev Wire (X : Type) := X → Prop
abbrev Store (X : Type) := Wire X → Prop
variable {X : Type}

def put (A : Store X) (w : Wire X) : Store X := fun f => A f ∨ f = w

/-- First count all gates, then count just the NOTs. -/
inductive Build : Store X → Store X → Nat → Nat → Prop where
  | skip {A} : Build A A 0 0
  | andG {A : Store X} {u v : Wire X} : A u → A v → Build A (put A (fun x => u x ∧ v x)) 1 0
  | orG {A : Store X} {u v : Wire X} : A u → A v → Build A (put A (fun x => u x ∨ v x)) 1 0
  | notG {A : Store X} {u : Wire X} : A u → Build A (put A (fun x => ¬ u x)) 1 1
  | seq {A B C s p t q} : Build A B s p → Build B C t q → Build A C (s + t) (p + q)

variable {A B C : Store X} {s p : Nat}

def Sub (A B : Store X) : Prop := ∀ ⦃w⦄, A w → B w

theorem Build.keep (h : Build A B s p) : Sub A B := by
  induction h with
  | skip => exact fun _ hw => hw
  | seq _ _ h₁ h₂ => exact fun _ hw => h₂ (h₁ hw)
  | _ => exact fun _ hw => .inl hw

theorem Build.lift (h : Build A B s p) (ha : Sub A C) :
    ∃ D, Build C D s p ∧ Sub B D := by
  induction h generalizing C with
  | skip => exact ⟨_, .skip, ha⟩
  | andG u v => exact ⟨_, .andG (ha u) (ha v), fun _ hw => hw.imp (fun h => ha h) id⟩
  | orG u v => exact ⟨_, .orG (ha u) (ha v), fun _ hw => hw.imp (fun h => ha h) id⟩
  | notG u => exact ⟨_, .notG (ha u), fun _ hw => hw.imp (fun h => ha h) id⟩
  | seq _ _ h₁ h₂ =>
    obtain ⟨_, b, hb⟩ := h₁ ha
    obtain ⟨_, c, hc⟩ := h₂ hb
    exact ⟨_, b.seq c, hc⟩

def total (s : Nat → Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => total s m + s m

/-- Run separate monotone circuits once each, with their original inputs. -/
theorem batch (f : Nat → Wire X) (size : Nat → Nat) (m : Nat)
    (h : ∀ i < m, ∃ B, Build A B (size i) 0 ∧ B (f i)) :
    ∃ B, Build A B (total size m) 0 ∧ ∀ i < m, B (f i) := by
  induction m with
  | zero => exact ⟨_, .skip, by simp⟩
  | succ m ih =>
    obtain ⟨B, b, hb⟩ := ih fun i hi => h i (by omega)
    obtain ⟨_, c, hc⟩ := h m (by omega)
    obtain ⟨D, d, hd⟩ := c.lift b.keep
    refine ⟨D, b.seq d, fun i hi => ?_⟩
    by_cases e : i = m
    · subst i; exact hd hc
    · exact d.keep (hb i (by omega))

theorem parallel (f : Nat → Wire X) (m : Nat)
    (h : ∀ i < m, ∃ B, Build A B 1 0 ∧ B (f i)) :
    ∃ B, Build A B m 0 ∧ ∀ i < m, B (f i) := by
  have count : total (fun _ => 1) m = m := by
    clear h
    induction m <;> simp_all [total]
  simpa only [count] using batch f (fun _ => 1) m h

theorem anyGate (f : Nat → Wire X) {m : Nat} (pos : 0 < m)
    (h : ∀ i < m, A (f i)) :
    ∃ B, Build A B (m - 1) 0 ∧ B (fun x => ∃ i < m, f i x) := by
  induction m with
  | zero => omega
  | succ m ih =>
    by_cases z : m = 0
    · subst m
      refine ⟨A, .skip, ?_⟩
      simpa using h 0 (by omega)
    obtain ⟨B, b, hb⟩ := ih (by omega) fun i hi => h i (by omega)
    have g := b.seq (.orG hb (b.keep (h m (by omega))))
    rw [show m - 1 + 1 = m + 1 - 1 by omega] at g
    refine ⟨_, g, .inr ?_⟩
    funext x
    apply propext
    constructor
    · rintro ⟨i, hi, hf⟩
      by_cases e : i = m
      · exact .inr (e ▸ hf)
      · exact .inl ⟨i, by omega, hf⟩
    · rintro (⟨i, hi, hf⟩ | hf)
      · exact ⟨i, by omega, hf⟩
      · exact ⟨m, by omega, hf⟩


def mask (live : Wire X) (r : X → Nat) (i : Nat) : Wire X :=
  fun x => live x ∧ r x = i

def Cuts (A : Store X) (r : X → Nat) (k : Nat) : Prop :=
  ∀ i, 0 < i → i < k → A (fun x => i ≤ r x)

/-- Split adjacent pairs in parallel. For odd k the last parent is a singleton. -/
theorem refinePairs (live : Wire X) (r : X → Nat) {k : Nat} (hk : 2 ≤ k)
    (range : ∀ x, r x < k) (cuts : Cuts A r k)
    (parents : ∀ i < (k + 1) / 2, A (mask live (fun x => r x / 2) i)) :
    ∃ D, Build A D (3 * (k / 2)) 1 ∧ ∀ i < k, D (mask live r i) := by
  let m := k / 2
  let parent := mask live (fun x => r x / 2)
  let right := fun i => mask live r (2 * i + 1)
  have makeRight : ∀ i < m, ∃ B, Build A B 1 0 ∧ B (right i) := by
    intro i hi
    refine ⟨_, .andG (parents i (by omega)) (cuts (2 * i + 1) (by omega) (by omega)),
      .inr ?_⟩
    funext x
    apply propext
    simp only [right, mask]
    constructor
    · rintro ⟨a, e⟩; exact ⟨⟨a, by omega⟩, by omega⟩
    · rintro ⟨⟨a, e⟩, c⟩; exact ⟨a, by omega⟩
  obtain ⟨B, b, hb⟩ := parallel right m makeRight
  obtain ⟨C, c, hc⟩ := anyGate right (m := m) (by omega) hb
  let low : Wire X := fun x => ¬ ∃ i < m, right i x
  let D := put C low
  have d : Build C D 1 1 := .notG hc
  have makeLeft : ∀ i < m, ∃ E, Build D E 1 0 ∧ E (mask live r (2 * i)) := by
    intro i hi
    have hp : D (parent i) := d.keep (c.keep (b.keep (parents i (by omega))))
    have hl : D low := .inr rfl
    refine ⟨_, .andG hp hl, .inr ?_⟩
    funext x
    apply propext
    simp only [parent, mask]
    constructor
    · rintro ⟨a, e⟩
      refine ⟨⟨a, by omega⟩, ?_⟩
      rintro ⟨j, _, _, odd⟩
      omega
    · rintro ⟨⟨a, e⟩, l⟩
      refine ⟨a, ?_⟩
      apply Classical.byContradiction
      intro ne
      exact l ⟨i, hi, a, by omega⟩
  obtain ⟨E, e, he⟩ := parallel (fun i => mask live r (2 * i)) m makeLeft
  have cost := (((b.seq c).seq d).seq e)
  rw [show m + (m - 1) + 1 + m = 3 * (k / 2) by omega] at cost
  refine ⟨E, cost, fun j hj => ?_⟩
  by_cases odd : j = 2 * (j / 2) + 1
  · have h := e.keep (d.keep (c.keep (hb (j / 2) (by omega))))
    unfold right at h
    rwa [← odd] at h
  have even : j = 2 * (j / 2) := by omega
  by_cases paired : j / 2 < m
  · have h := he (j / 2) paired
    rwa [← even] at h
  have tail : mask live r j = parent (j / 2) := by
    funext x
    simp only [mask, parent]
    have := range x
    rw [show r x / 2 = j / 2 ↔ r x = j by omega]
  rw [tail]
  exact e.keep (d.keep (c.keep (b.keep (parents _ (by omega)))))


/-- Use at most h NOTs. The pair split also accounts for the OR tree. -/
theorem decode (live : Wire X) (hl : A live) (h : Nat) (r : X → Nat) {k : Nat}
    (pos : 0 < k) (fits : k ≤ 2 ^ h) (range : ∀ x, r x < k)
    (cuts : Cuts A r k) :
    ∃ B p, Build A B (3 * (k - 1)) p ∧ p ≤ h ∧ ∀ i < k, B (mask live r i) := by
  induction h generalizing k r with
  | zero =>
    simp only [Nat.pow_zero] at fits
    have e : k = 1 := by omega
    subst k
    refine ⟨A, 0, .skip, Nat.le_refl _, fun i hi => ?_⟩
    have eq : mask live r i = live := by
      funext x
      have := range x
      simp [mask, show r x = i by omega]
    rwa [eq]
  | succ h ih =>
    rw [Nat.pow_succ] at fits
    by_cases small : k = 1
    · have pow : 0 < 2 ^ h := Nat.pow_pos (by decide)
      obtain ⟨B, p, b, hp, lb⟩ := ih r pos (by omega) range cuts
      exact ⟨B, p, b, by omega, lb⟩
    let half := fun x => r x / 2
    have hc : Cuts A half ((k + 1) / 2) := by
      intro i hi lt
      have eq : (fun x => i ≤ half x) = (fun x => 2 * i ≤ r x) := by
        funext x
        unfold half
        exact propext (by omega)
      rw [eq]
      exact cuts _ (by omega) (by omega)
    have hr : ∀ x, half x < (k + 1) / 2 := by
      intro x
      unfold half
      have := range x
      omega
    obtain ⟨B, p, b, hp, parent⟩ := ih half (by omega) (by omega) hr hc
    have bc : Cuts B r k := fun i gt lt => b.keep (cuts i gt lt)
    obtain ⟨D, d, hd⟩ := refinePairs live r (by omega) range bc parent
    have g := b.seq d
    rw [show 3 * ((k + 1) / 2 - 1) + 3 * (k / 2) = 3 * (k - 1) by omega] at g
    exact ⟨_, _, g, by omega, hd⟩

/-- Only the guard, rank cuts and candidate outputs are needed from A. -/
theorem select (live : Wire X) (hl : A live) (h : Nat) (r : X → Nat) {k : Nat}
    (pos : 0 < k) (fits : k ≤ 2 ^ h) (range : ∀ x, r x < k) (cuts : Cuts A r k)
    (data : Nat → Wire X) (hd : ∀ i < k, A (data i)) :
    ∃ B p, Build A B (5 * k - 4) p ∧ p ≤ h ∧ B (fun x => live x ∧ data (r x) x) := by
  obtain ⟨B, p, b, hp, active⟩ := decode live hl h r pos fits range cuts
  let term := fun i x => mask live r i x ∧ data i x
  obtain ⟨C, c, hc⟩ := parallel (A := B) term k fun i hi =>
    ⟨_, .andG (active i hi) (b.keep (hd i hi)), .inr rfl⟩
  obtain ⟨D, d, out⟩ := anyGate term pos hc
  have g := (b.seq c).seq d
  rw [show 3 * (k - 1) + k + (k - 1) = 5 * k - 4 by omega] at g
  refine ⟨D, p, g, hp, ?_⟩
  have eq : (fun x => ∃ i < k, term i x) = (fun x => live x ∧ data (r x) x) := by
    funext x
    apply propext
    constructor
    · rintro ⟨i, _, ⟨a, e⟩, u⟩
      exact ⟨a, e.symm ▸ u⟩
    · rintro ⟨a, u⟩
      exact ⟨r x, range x, ⟨a, rfl⟩, u⟩
  rwa [eq] at out

#print axioms select


open Classical in
noncomputable def weight (bits : Nat → Wire X) : Nat → X → Nat
  | 0, _ => 0
  | i + 1, x => weight bits i x + if bits i x then 1 else 0

theorem weightBound (bits : Nat → Wire X) (n : Nat) (x : X) :
    weight bits n x ≤ n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ i ih =>
    rw [weight]
    split <;> omega

/-- Include j = 0 and every overlarge cutoff by using free constants. -/
theorem thresholds (bits : Nat → Wire X) (n : Nat)
    (one : A (fun _ => True)) (zero : A (fun _ => False))
    (inputs : ∀ i < n, A (bits i)) :
    ∃ B, Build A B (n * (n + 1)) 0 ∧ ∀ j : Nat, B (fun x => j ≤ weight bits n x) := by
  induction n with
  | zero =>
    refine ⟨A, .skip, fun j => ?_⟩
    cases j with
    | zero => simpa [weight] using one
    | succ i => simpa [weight] using zero
  | succ n ih =>
    obtain ⟨B, b, prev⟩ := ih fun i hi => inputs i (by omega)
    let use := fun j x => bits n x ∧ j ≤ weight bits n x
    obtain ⟨C, c, hc⟩ := parallel (A := B) use (n + 1) fun j _ =>
      ⟨_, .andG (b.keep (inputs n (by omega))) (prev j), .inr rfl⟩
    let row := fun j x => (j + 1 ≤ weight bits n x) ∨ use j x
    obtain ⟨D, d, hd⟩ := parallel (A := C) row (n + 1) fun j hj =>
      ⟨_, .orG (c.keep (prev (j + 1))) (hc j hj), .inr rfl⟩
    have g := (b.seq c).seq d
    have cost : n * (n + 1) + (n + 1) + (n + 1) = (n + 1) * (n + 1 + 1) := by
      rw [Nat.mul_succ (n + 1), Nat.succ_mul]
    rw [cost] at g
    refine ⟨D, g, fun j => ?_⟩
    cases j with
    | zero => simpa using g.keep one
    | succ j =>
      by_cases hj : j < n + 1
      · have eq : (fun x => j + 1 ≤ weight bits (n + 1) x) = row j := by
          funext x
          apply propext
          simp only [weight, row, use]
          split <;> simp_all only [false_and, true_and, or_false] <;> omega
        rw [eq]
        exact hd j hj
      · have eq : (fun x => j + 1 ≤ weight bits (n + 1) x) = fun _ => False := by
          funext x
          have := weightBound bits (n + 1) x
          exact propext (iff_false_intro (by omega))
        rw [eq]
        exact g.keep zero


theorem contains (start : Nat → Nat) (first : start 0 = 1) (k w : Nat)
    (positive : 0 < w) (last : w < start k) :
    ∃ i < k, start i ≤ w ∧ w < start (i + 1) := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases h : start k ≤ w
    · exact ⟨k, by omega, h, last⟩
    obtain ⟨i, hi, left, right⟩ := ih (by omega)
    exact ⟨i, by omega, left, right⟩

/-- Locate positive weights in half-open intervals. Assign weight zero rank zero
    for the internal cuts, independently of the guard on the output. -/
theorem locate (w : X → Nat) (start : Nat → Nat) {k : Nat}
    (first : start 0 = 1) (last : ∀ x, w x < start k) (pos : 0 < k)
    (order : ∀ i j, i < j → j ≤ k → start i < start j) :
    ∃ r : X → Nat, (∀ x, r x < k) ∧
      (∀ x, 0 < w x → start (r x) ≤ w x ∧ w x < start (r x + 1)) ∧
      (∀ i, 0 < i → i < k → ∀ x, i ≤ r x ↔ start i ≤ w x) := by
  have existsAt (x : X) : ∃ i < k, (w x = 0 → i = 0) ∧
      (0 < w x → start i ≤ w x ∧ w x < start (i + 1)) := by
    by_cases z : w x = 0
    · exact ⟨0, pos, fun _ => rfl, by omega⟩
    obtain ⟨i, hi, inside⟩ := contains start first k (w x) (by omega) (last x)
    exact ⟨i, hi, by omega, fun _ => inside⟩
  let r := fun x => Classical.choose (existsAt x)
  have hr (x : X) := Classical.choose_spec (existsAt x)
  refine ⟨r, fun x => (hr x).1, fun x => (hr x).2.2, ?_⟩
  intro i hi lt x
  have bound : r x < k := (hr x).1
  by_cases z : w x = 0
  · have eq : r x = 0 := (hr x).2.1 z
    have := order 0 i hi (by omega)
    omega
  have inside : start (r x) ≤ w x ∧ w x < start (r x + 1) := (hr x).2.2 (by omega)
  by_cases le : i ≤ r x
  · by_cases e : i = r x
    · rw [e]; omega
    have := order i (r x) (by omega) (by omega)
    omega
  by_cases e : r x + 1 = i
  · rw [← e]; omega
  have := order (r x + 1) i (by omega) (by omega)
  omega

/-- Exactly the constants and original input wires, with no input negations. -/
def initial (bits : Nat → Wire X) (n : Nat) : Store X :=
  fun w => w = (fun _ => False) ∨ w = (fun _ => True) ∨ ∃ i < n, w = bits i

/-- A single output for any fixed interval witnesses. For the Boolean cube
    take X = Fin n → Bool and bits i to be projection i for i < n.
    The budget h can be any natural number with k ≤ 2^h. -/
theorem intervals (bits : Nat → Wire X) (n k h : Nat) (start size : Nat → Nat)
    (f : Wire X) (data : Nat → Wire X) (pos : 0 < k) (fits : k ≤ 2 ^ h)
    (first : start 0 = 1) (last : start k = n + 1)
    (order : ∀ i j, i < j → j ≤ k → start i < start j)
    (zero : ∀ x, weight bits n x = 0 → ¬ f x)
    (localCircuits : ∀ i < k, ∃ B, Build (initial bits n) B (size i) 0 ∧ B (data i))
    (agree : ∀ i < k, ∀ x, start i ≤ weight bits n x → weight bits n x < start (i+1) →
      (data i x ↔ f x)) :
    ∃ B p, Build (initial bits n) B (total size k + n * (n + 1) + (5 * k - 4)) p ∧
      p ≤ h ∧ B f := by
  obtain ⟨A, a, ha⟩ := batch data size k localCircuits
  obtain ⟨B, b, hb⟩ := thresholds (A := A) bits n (a.keep (.inr (.inl rfl)))
    (a.keep (.inl rfl)) (fun i hi => a.keep (.inr (.inr ⟨i, hi, rfl⟩)))
  have upper (x : X) : weight bits n x < start k := by
    rw [last]
    exact Nat.lt_succ_of_le (weightBound bits n x)
  obtain ⟨r, range, inside, cut⟩ := locate (weight bits n) start first upper pos order
  have cuts : Cuts B r k := by
    intro i hi lt
    have eq := funext fun x => propext (cut i hi lt x)
    rw [eq]
    exact hb _
  let live : Wire X := fun x => 1 ≤ weight bits n x
  obtain ⟨C, p, c, hp, out⟩ := select live (hb 1) h r pos fits range cuts data
    (fun i hi => b.keep (ha i hi))
  have eq : (fun x => live x ∧ data (r x) x) = f := by
    funext x
    apply propext
    by_cases e : weight bits n x = 0
    · simp [live, e, zero x e]
    have hl : live x := Nat.pos_of_ne_zero e
    obtain ⟨lo, up⟩ := inside x hl
    exact (and_iff_right hl).trans (agree (r x) (range x) x lo up)
  rw [eq] at out
  exact ⟨C, p, by simpa using (a.seq b).seq c, hp, out⟩

#print axioms intervals


/- The adverse test concerns selectors with independent data or explicit masks. -/
def Inc (A : Store X) (x y : X) : Prop := ∀ ⦃w⦄, A w → w x → w y

theorem Inc.putWire {x y : X} {w : Wire X} (a : Inc A x y) (h : w x → w y) :
    Inc (put A w) x y := by
  rintro _ (hw | rfl)
  · exact a hw
  · exact h

/-- Code the inputs to NOT gates in execution order, most significant first. -/
theorem transcript (b : Build A B s p) :
    ∃ code : X → Nat, (∀ x, code x < 2 ^ p) ∧
      ∀ x y, Inc A x y → code x ≤ code y ∧ (code x = code y → Inc B x y) := by
  classical
  induction b with
  | skip => exact ⟨fun _ => 0, fun _ => by simp, fun _ _ a => ⟨Nat.le_refl _, fun _ => a⟩⟩
  | andG u v =>
    exact ⟨fun _ => 0, fun _ => by simp, fun _ _ a =>
      ⟨Nat.le_refl _, fun _ => a.putWire fun h => ⟨a u h.1, a v h.2⟩⟩⟩
  | orG u v =>
    exact ⟨fun _ => 0, fun _ => by simp, fun _ _ a =>
      ⟨Nat.le_refl _, fun _ => a.putWire fun h => h.imp (a u) (a v)⟩⟩
  | @notG A u hu =>
    refine ⟨fun x => if u x then 1 else 0, fun x => ?_, fun x y a => ?_⟩
    · dsimp only
      split <;> decide
    · by_cases hx : u x
      · simp [hx, a hu hx]
        exact a.putWire fun h => (h hx).elim
      by_cases hy : u y
      · simp [hx, hy]
      simp [hx, hy]
      exact a.putWire fun _ => hy
  | @seq A B C s p t q b c ih₁ ih₂ =>
    obtain ⟨f, hf, mf⟩ := ih₁
    obtain ⟨g, hg, mg⟩ := ih₂
    have sep {x y : X} (lt : f x < f y) :
        f x * 2 ^ q + g x < f y * 2 ^ q := by
      have le := Nat.mul_le_mul_right (2 ^ q) (show f x + 1 ≤ f y from lt)
      rw [Nat.succ_mul] at le
      have := hg x
      omega
    refine ⟨fun x => f x * 2 ^ q + g x, fun x => ?_, fun x y a => ?_⟩
    · dsimp only
      rw [Nat.pow_add]
      have le := Nat.mul_le_mul_right (2 ^ q) (show f x + 1 ≤ 2 ^ p from hf x)
      rw [Nat.succ_mul] at le
      have := hg x
      omega
    · dsimp only
      obtain ⟨le, pass⟩ := mf x y a
      by_cases eq : f x = f y
      · obtain ⟨le', pass'⟩ := mg x y (pass eq)
        rw [eq]
        exact ⟨by omega, fun h => pass' (by omega)⟩
      have := sep (x := x) (y := y) (by omega)
      exact ⟨by omega, fun _ => by omega⟩

/-- Between each two checkpoints of an ascending chain, some retained wire drops. -/
theorem dropBound (b : Build A B s p) (pt : Nat → X) (k : Nat)
    (step : ∀ i, i + 1 < k → ∃ y, Inc A (pt i) y ∧ Inc A y (pt (i + 1)) ∧
      ¬ Inc B (pt i) y) : k ≤ 2 ^ p := by
  obtain ⟨code, bound, mono⟩ := transcript b
  have run (i : Nat) (hi : i < k) : i ≤ code (pt i) := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih =>
      obtain ⟨y, a, c, drop⟩ := step i hi
      obtain ⟨le, pass⟩ := mono _ _ a
      have ne : code (pt i) ≠ code y := fun eq => drop (pass eq)
      have := (mono _ _ c).1
      have := ih (by omega)
      omega
  by_cases z : k = 0
  · exact z ▸ Nat.zero_le _
  have := run (k - 1) (by omega)
  have := bound (pt (k - 1))
  omega

#print axioms dropBound
end Interval
