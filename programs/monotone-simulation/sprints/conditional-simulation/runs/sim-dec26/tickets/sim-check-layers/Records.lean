import Std

/-!
A separate compatibility graph for the selected-layer check.
There is a part for each numbered wire and one additional anchor.
A binary gate can justify one of its outputs by inspecting only one input.
Vertices in a part are the entries of cards. The anchor tests output one
and permits the one entry of each input i precisely on the edge labelled x i.
-/
namespace Records
abbrev Values := Nat → Bool

inductive Op
  | fixed (b : Bool)
  | input (j : Nat)
  | inv (i : Nat)
  | both (i j : Nat)
  | either (i j : Nat)
  deriving DecidableEq

def earlier (k : Nat) : Op → Prop
  | .fixed _ | .input _ => True
  | .inv i => i < k
  | .both i j | .either i j => i < k ∧ j < k

def eval (y v : Values) : Op → Bool
  | .fixed b => b
  | .input j => y j
  | .inv i => !(v i)
  | .both i j => v i && v j
  | .either i j => v i || v j

structure Card where
  bit : Bool
  asks : List (Nat × Bool)

def cards : Op → List Card
  | .fixed b => [⟨b, []⟩]
  | .input _ => [⟨false, []⟩, ⟨true, []⟩]
  | .inv i => [⟨true, [(i, false)]⟩, ⟨false, [(i, true)]⟩]
  | .both i j =>
      [⟨false, [(i, false)]⟩, ⟨false, [(j, false)]⟩, ⟨true, [(i, true), (j, true)]⟩]
  | .either i j =>
      [⟨true, [(i, true)]⟩, ⟨true, [(j, true)]⟩, ⟨false, [(i, false), (j, false)]⟩]

theorem width (op : Op) : (cards op).length ≤ 3 := by cases op <;> simp [cards]

def matchesAll (c : Card) (v : Values) : Prop :=
  ∀ a ∈ c.asks, a.2 = v a.1

theorem earlierQuery {k : Nat} {op : Op} (top : earlier k op) {c : Card}
    (valid : c ∈ cards op) {a : Nat × Bool} (h : a ∈ c.asks) : a.1 < k := by
  cases op <;> simp [cards] at valid
  · subst c; simp at h
  · rcases valid with rfl | rfl <;> simp at h
  · rcases valid with rfl | rfl <;> simp_all [earlier]
  all_goals
    simp only [earlier] at top
    rcases valid with rfl | rfl | rfl <;> simp at h <;>
      (first | subst a; simp [top] | rcases h with rfl | rfl <;> simp [top])

/-- A record needs to agree only with the producers it names. -/
theorem cell (op : Op) (y v : Values) (b : Bool) :
    b = eval y v op ↔ ∃ c ∈ cards op, c.bit = b ∧ matchesAll c v ∧
      (∀ j, op = .input j → b = y j) := by
  cases op with
  | fixed z => cases b <;> cases z <;> simp [cards, eval, matchesAll]
  | input j => cases b <;> simp [cards, eval, matchesAll]
  | inv i => cases b <;> cases hi : v i <;> simp [cards, eval, matchesAll, hi]
  | both i j | either i j =>
    cases b <;> cases hi : v i <;> cases hj : v j <;> simp [cards, eval, matchesAll, hi, hj]

theorem respect (op : Op) {k : Nat} (top : earlier k op) (y v w : Values)
    (prev : ∀ j < k, v j = w j) : eval y v op = eval y w op := by
  cases op with
  | fixed _ | input _ => rfl
  | inv i => simp [eval, prev i top]
  | both i j | either i j =>
    simp only [earlier] at top
    simp [eval, prev i top.1, prev j top.2]

/-- A numbered DAG together with its gate-by-gate evaluation on every word.
    The input wires are 2,...,r+1, even inputs that are never read. -/
structure Net where
  r : Nat
  n : Nat
  out : Nat
  valid : out < n
  room : 2 + r ≤ n
  op : Nat → Op
  layout : ∀ i < n, ∀ j, op i = .input j ↔ j < r ∧ i = 2+j
  top : ∀ i < n, earlier i (op i)
  val : Values → Values
  law : ∀ y i, i < n → val y i = eval y (val y) (op i)

variable (G : Net)

def accepts (x : Values) : Prop := G.val x G.out = true

/-- Pick one record per part. The first predicate is vertex membership.
    The second is the condition on all ordered pairs of distinct parts.
    The last two are the only conditions on edges to the anchor. -/
def transversal (x : Values) : Prop :=
  ∃ c : Nat → Card,
    (∀ i < G.n, c i ∈ cards (G.op i)) ∧
    (∀ i < G.n, ∀ j < G.n, j ≠ i → ∀ b, (j, b) ∈ (c i).asks → b = (c j).bit) ∧
    (∀ j < G.r, (c (2+j)).bit = true → x j = true) ∧
    (c G.out).bit = true

/-- For an arbitrary signed circuit, the graph computes its upward closure. -/
theorem closure (x : Values) :
    transversal G x ↔ ∃ y, (∀ j < G.r, y j = true → x j = true) ∧ accepts G y := by
  constructor
  · rintro ⟨c, mem, edge, allow, high⟩
    let v i := (c i).bit
    let y j := v (2+j)
    have recs (i : Nat) (hi : i < G.n) : v i = eval y v (G.op i) := by
      apply (cell _ _ _ _).mpr
      refine ⟨c i, mem i hi, rfl, ?_, ?_⟩
      · rintro ⟨j, b⟩ h
        have hji : j < i := earlierQuery (G.top i hi) (mem i hi) h
        exact edge i hi j (by omega) (by omega) b h
      · intro j e
        exact congrArg v (((G.layout i hi j).mp e).2)
    have same (i : Nat) (hi : i < G.n) : v i = G.val y i := by
      induction i using Nat.strongRecOn with
      | ind i ih =>
        rw [recs i hi, G.law y i hi]
        exact respect (G.op i) (G.top i hi) y v _ (fun j hj => ih j hj (by omega))
    exact ⟨y, allow, (same G.out G.valid).symm.trans high⟩
  · rintro ⟨y, sub, high⟩
    have make (i : Nat) : ∃ c : Card, i < G.n → c ∈ cards (G.op i) ∧
        c.bit = G.val y i ∧ matchesAll c (G.val y) := by
      by_cases hi : i < G.n
      · obtain ⟨c, h, v, m, _⟩ := (cell _ _ _ _).mp (G.law y i hi)
        exact ⟨c, fun _ => ⟨h, v, m⟩⟩
      · exact ⟨⟨false, []⟩, fun h => (hi h).elim⟩
    obtain ⟨c, h⟩ := Classical.axiomOfChoice make
    refine ⟨c, fun i hi => (h i hi).1, ?_, ?_, ((h _ G.valid).2.1).trans high⟩
    · intro i hi j hj _ b hb
      rw [(h j hj).2.1]
      exact (h i hi).2.2 (j,b) hb
    · intro j hj active
      have room := G.room
      have ok : 2+j < G.n := by omega
      have eq := G.law y (2+j) ok
      rw [(G.layout _ ok j).mpr ⟨hj, rfl⟩] at eq
      apply sub j hj
      exact eq.symm.trans (((h _ ok).2.1).symm.trans active)

theorem increasing (mono : ∀ y x, (∀ j < G.r, y j = true → x j = true) →
    accepts G y → accepts G x) (x : Values) : transversal G x ↔ accepts G x := by
  rw [closure]
  exact ⟨fun ⟨y, sub, h⟩ => mono y x sub h, fun h => ⟨x, fun _ _ => id, h⟩⟩

#print axioms width
#print axioms closure
#print axioms increasing

end Records
