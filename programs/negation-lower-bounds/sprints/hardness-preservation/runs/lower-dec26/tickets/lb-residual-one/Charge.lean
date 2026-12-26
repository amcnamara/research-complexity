import Std.Tactic

/- Capacities and the two cases of the inductive charge in tree.md. -/
namespace Charge

def step (a b c : Nat) : Nat := a + b + c - 1

theorem capacity (d a b c : Nat) (ha : a ≤ d) (hb : b ≤ d) (hc : c ≤ 1) :
    step a b c ≤ 2 * d := by unfold step; omega

theorem passes (a b c : Nat) (two : 2 ≤ a + b + c) :
    1 ≤ step a b c := by unfold step; omega

/-- 'x,y,z' are lower scores, 'a,b,c' upper scores. The three child sets
    have sizes 'i,j,k'. A covered parent label needs two children at zero base. -/
theorem charge (x y z a b c i j k r : Nat)
    (ha : x + i ≤ a) (hb : y + j ≤ b) (hc : z + k ≤ c)
    (every : r ≤ i + j + k) (twice : x + y + z = 0 → 2 * r ≤ i + j + k) :
    step x y z + r ≤ step a b c := by
  unfold step
  by_cases h : x + y + z = 0
  · have := twice h
    omega
  · omega

theorem upper (x y z a b c i j k : Nat)
    (ha : a ≤ x + i) (hb : b ≤ y + j) (hc : c ≤ z + k) :
    step a b c ≤ step x y z + (i + j + k) := by unfold step; omega

/-- A full band of separation forces a strict transcript increase. -/
theorem crossing (lo hi p : Nat) (hp : 0 < p) (sep : lo + p ≤ hi) :
    lo / p < hi / p := by
  change lo / p + 1 ≤ hi / p
  rw [Nat.le_div_iff_mul_le hp, Nat.add_mul, Nat.one_mul]
  exact Nat.le_trans (Nat.add_le_add_right (Nat.div_mul_le_self lo p) p) sep

theorem margin (h u f b : Nat) (many : h + 2 * u + 10 < f) :
    b + 7 + u + (h + u) ≤ b + (f - 1) := by omega

/-- Decompose the original charge into tree, exceptional and graph inputs. -/
theorem account (r f e g m c w a : Nat) (split : r = f + e + g)
    (tree : f ≤ a) (graph : g * m ≤ c + w) :
    r * m ≤ (a + e) * m + c + w := by
  rw [split, Nat.add_mul, Nat.add_mul, Nat.add_mul]
  have := Nat.mul_le_mul_right m tree
  omega

/-- If a single bit is needed through a positive cofactor pair, it changes
    upwards on any pivotal edge not covered by either correction. -/
theorem pivotal (a₀ a₁ b₀ b₁ j₀ j₁ : Bool)
    (na : a₁ = false) (yb : b₀ = true)
    (no : (a₀ || (b₀ && j₀)) = false) (yes : (a₁ || (b₁ && j₁)) = true) :
    j₀ = false ∧ j₁ = true := by
  cases j₀ <;> cases j₁ <;> simp_all

/-- A record stores the true baseline bit, the isolated upper bounds on
    a list of losing witnesses, and the low and joint scores. -/
structure Probe (α : Type) where
  base : Bool
  iso : α → Bool
  low : Nat
  high : Nat

variable {α : Type}

def majority (a b c : Bool) := (a && b) || ((a || b) && c)

def node (a b c : Probe α) : Probe α :=
  ⟨majority a.base b.base c.base, fun j => majority (a.iso j) (b.iso j) (c.iso j),
   step a.low b.low c.low, step a.high b.high c.high⟩

def rise (a : Probe α) (j : α) := ((!a.base) && a.iso j).toNat

def count (a : Probe α) : List α → Nat
  | [] => 0
  | j :: js => rise a j + count a js

def valid (a : Probe α) (js : List α) : Prop :=
  a.base.toNat ≤ a.low ∧ a.low + count a js ≤ a.high

theorem increment (a b c x y z : Bool) :
    ((!majority a b c) && majority x y z).toNat ≤
      ((!a) && x).toNat + ((!b) && y).toNat + ((!c) && z).toNat := by
  cases a <;> cases b <;> cases c <;> cases x <;> cases y <;> cases z <;> decide

theorem pairNeeded (x y z : Bool) :
    2 * (majority x y z).toNat ≤ x.toNat + y.toNat + z.toNat := by
  cases x <;> cases y <;> cases z <;> decide

theorem combine (a b c : Probe α) (js : List α)
    (ha : valid a js) (hb : valid b js) (hc : valid c js) : valid (node a b c) js := by
  obtain ⟨ha, ra⟩ := ha
  obtain ⟨hb, rb⟩ := hb
  obtain ⟨hc, rc⟩ := hc
  constructor
  · have h := pairNeeded a.base b.base c.base
    change (majority a.base b.base c.base).toNat ≤ step a.low b.low c.low
    unfold step
    omega
  · apply charge _ _ _ _ _ _ _ _ _ _ ra rb rc
    · clear ra rb rc
      induction js with
      | nil => simp [count]
      | cons j js ih =>
        have h : rise (node a b c) j ≤ rise a j + rise b j + rise c j :=
          increment a.base b.base c.base (a.iso j) (b.iso j) (c.iso j)
        simp only [count]
        omega
    · intro zero
      have off (p : Probe α) (hp : p.base.toNat ≤ p.low) (hl : p.low = 0) :
          p.base = false := by
        cases h : p.base <;> simp [h, hl] at *
      have ax := off a ha (by omega)
      have bx := off b hb (by omega)
      have cx := off c hc (by omega)
      clear ra rb rc
      induction js with
      | nil => simp [count]
      | cons j js ih =>
        have h : 2 * rise (node a b c) j ≤ rise a j + rise b j + rise c j := by
          simp only [rise, node, ax, bx, cx, Bool.not_false, Bool.true_and]
          exact pairNeeded (a.iso j) (b.iso j) (c.iso j)
        simp only [count]
        omega

inductive Tree (α : Type) : Type where
  | seed (info : Probe α)
  | gate (left right fresh : Tree α)

def allLeaves (js : List α) : Tree α → Prop
  | .seed p => valid p js
  | .gate l r h => allLeaves js l ∧ allLeaves js r ∧ allLeaves js h

def evaluate : Tree α → Probe α
  | .seed p => p
  | .gate l r h => node (evaluate l) (evaluate r) (evaluate h)

theorem aggregate (js : List α) (t : Tree α) (ok : allLeaves js t) :
    valid (evaluate t) js := by
  induction t with
  | seed => exact ok
  | gate l r h il ir ih =>
    exact combine _ _ _ _ (il ok.1) (ir ok.2.1) (ih ok.2.2)

theorem twoTrees (js : List α) (l r : Tree α)
    (hl : allLeaves js l) (hr : allLeaves js r)
    (cover : ∀ j ∈ js, 1 ≤ rise (evaluate l) j + rise (evaluate r) j) :
    (evaluate l).low + (evaluate r).low + js.length ≤
    (evaluate l).high + (evaluate r).high := by
  have many : js.length ≤ count (evaluate l) js + count (evaluate r) js := by
    clear hl hr
    induction js with
    | nil => simp
    | cons j js ih =>
      have first := cover j (by simp)
      have rest := ih (fun k hk => cover k (by simp [hk]))
      simp only [count, List.length_cons]
      omega
  have left := (aggregate js l hl).2
  have right := (aggregate js r hr).2
  omega

#print axioms increment
#print axioms pairNeeded
#print axioms combine
#print axioms aggregate
#print axioms twoTrees

#print axioms capacity
#print axioms passes
#print axioms charge
#print axioms upper
#print axioms crossing
#print axioms margin
#print axioms account
#print axioms pivotal

end Charge
