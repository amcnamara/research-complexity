import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! A bit query can read one hidden group-one copy's evaluated bit directly,
or ask one XOR gate for its value on an arbitrary input mask. Group-zero
copies evaluate to zero. Earlier wiring and both possible parents are public.
-/
namespace EndpointBits

structure Pair where
  group : Bool
  u : Nat
  v : Nat

def Fit (h : Nat) (p : Pair) : Prop := p.u < 2^h ∧ p.v < 2^h ∧ p.u ≠ p.v

abbrev Mask := Bool → Nat → Bool
def test (q : Mask) (p : Pair) := q p.group p.u ^^ q p.group p.v

-- Before h tests, equal signatures suffice, separately within each group.
structure Cell (h : Nat) where
  cost : Nat
  accepts : Pair → Prop
  base : ∃ p, Fit h p ∧ p.group = false ∧ accepts p
  code : cost < h → ∀ b, ∃ f : Nat → Nat,
    (∀ i, f i < 2^cost) ∧ ∀ i j, f i = f j → accepts ⟨b,i,j⟩

theorem collision {h c : Nat} (lt : c < h) (touched : Finset Nat)
    (few : 2*touched.card < 2^h) (f : Nat → Nat) (hf : ∀ i, f i < 2^c) :
    ∃ i j, i < 2^h ∧ j < 2^h ∧ i ≠ j ∧ i ∉ touched ∧ f i = f j := by
  have le := Finset.le_card_sdiff touched (Finset.range (2^h))
  have pow := Nat.pow_le_pow_right (n := 2) (by decide) (Nat.succ_le_of_lt lt)
  rw [Nat.pow_succ] at pow
  rw [Finset.card_range] at le
  have more : (Finset.range (2^c)).card < (Finset.range (2^h) \ touched).card := by
    rw [Finset.card_range]
    omega
  obtain ⟨i, hi, j, hj, ne, eq⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to more
      (f := f) (fun a _ => Finset.mem_range.mpr (hf a))
  simp only [Finset.mem_sdiff, Finset.mem_range] at hi hj
  exact ⟨i, j, hi.1, hj.1, ne, hi.2, eq⟩

theorem refineCell {h : Nat} (C : Cell h) (q : Mask) :
    ∃ (D : Cell h) (a : Bool), D.cost = C.cost+1 ∧
      ∀ p, D.accepts p → C.accepts p ∧ test q p = a := by
  by_cases small : C.cost+1 < h
  · have newCode : ∀ b, ∃ f : Nat → Nat,
        (∀ i, f i < 2^(C.cost+1)) ∧
        ∀ i j, f i = f j → C.accepts ⟨b,i,j⟩ ∧ test q ⟨b,i,j⟩ = false := by
      intro b
      obtain ⟨f, hf, cover⟩ := C.code (by omega) b
      refine ⟨fun i => 2*f i + (q b i).toNat, ?_, ?_⟩
      · intro i
        have hfi := hf i
        rw [Nat.pow_succ]
        change 2*f i + (q b i).toNat < _
        cases q b i <;> simp <;> omega
      · intro i j same
        cases hi : q b i <;> cases hj : q b j <;>
          simp [test, hi, hj] at same ⊢ <;> first | omega | exact cover i j (by omega)
    obtain ⟨f, hf, cover⟩ := newCode false
    obtain ⟨i, j, hi, hj, ne, _, eq⟩ := collision small ∅
      (by simpa using Nat.two_pow_pos h) f hf
    exact ⟨⟨C.cost+1, fun p => C.accepts p ∧ test q p = false,
        ⟨⟨false,i,j⟩, ⟨hi,hj,ne⟩, rfl, cover i j eq⟩, fun _ => newCode⟩,
      false, rfl, fun _ hp => hp⟩
  · obtain ⟨p, fit, blue, ok⟩ := C.base
    exact ⟨⟨C.cost+1, fun x => C.accepts x ∧ test q x = test q p,
        ⟨p, fit, blue, ok, rfl⟩, fun lt => False.elim (small lt)⟩,
      test q p, rfl, fun _ hp => hp⟩

structure Data (r : Nat) where
  y : Nat → Bool
  pairs : Fin r → Pair

def legal {r : Nat} (h : Nat) (x : Data r) : Prop :=
  ∀ k, Fit h (x.pairs k) ∧
    ((x.pairs k).group = true → (x.y (x.pairs k).u ^^ x.y (x.pairs k).v) = true)

def outcome {r : Nat} (b : Bool) (x : Data r) : Prop :=
  if b then ∃ j, ∀ k, (x.pairs k).group = decide (k = j)
  else ∀ k, (x.pairs k).group = false

inductive Probe (r : Nat) where
  | read (i : Nat)
  | ask (k : Fin r) (q : Mask)

def response {r : Nat} (x : Data r) : Probe r → Bool
  | .read i => x.y i
  | .ask k q => test q (x.pairs k)

def survives {r : Nat} (h : Nat) : Nat → (Data r → Prop) → Prop
  | 0, F => ∀ b, ∃ x, F x ∧ legal h x ∧ outcome b x
  | k+1, F => ∀ q, ∃ a, survives h k (fun x => F x ∧ response x q = a)

def agrees {h r : Nat} (C : Fin r → Cell h) (T : Finset Nat) (x : Data r) : Prop :=
  (∀ i ∈ T, x.y i = false) ∧ ∀ k, (C k).accepts (x.pairs k)

theorem completions {h r : Nat} (C : Fin r → Cell h) (T : Finset Nat)
    (few : 2*T.card < 2^h) (low : (∑ k, (C k).cost) < r*h) (b : Bool) :
    ∃ x, agrees C T x ∧ legal h x ∧ outcome b x := by
  choose base fit blue ok using fun k => (C k).base
  cases b with
  | false =>
    exact ⟨⟨fun _ => false, base⟩, ⟨fun _ _ => rfl, ok⟩,
      fun k => ⟨fit k, by simp [blue]⟩, blue⟩
  | true =>
    have small : ∃ k, (C k).cost < h := by
      by_contra no
      have high := Finset.sum_le_sum (s := Finset.univ) (f := fun _ => h)
        (g := fun k => (C k).cost) (fun k _ => Nat.le_of_not_gt (fun lt => no ⟨k,lt⟩))
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin] at high
      change r*h ≤ _ at high
      omega
    obtain ⟨j, lt⟩ := small
    obtain ⟨f, hf, cover⟩ := (C j).code lt true
    obtain ⟨u,v,hu,hv,ne,free,eq⟩ := collision lt T few f hf
    let x : Data r := ⟨fun i => decide (i = u),
      fun k => if k = j then ⟨true,u,v⟩ else base k⟩
    refine ⟨x, ⟨?_, ?_⟩, ?_, ?_⟩
    · intro i hi
      have diff : i ≠ u := fun e => free (e ▸ hi)
      simp [x, diff]
    · intro k
      by_cases e : k = j
      · subst k
        simpa [x] using cover u v eq
      · simpa [x,e] using ok k
    · intro k
      by_cases e : k = j
      · simp [x, e, Fit, hu, hv, ne, Ne.symm ne]
      · simp [x, e, fit, blue]
    · simp only [outcome, if_true]
      refine ⟨j, fun k => ?_⟩
      by_cases e : k = j <;> simp [x, e, blue]

theorem adaptive {h r : Nat} (size : 2*(r*h) ≤ 2^h)
    (k : Nat) (C : Fin r → Cell h) (T : Finset Nat)
    (budget : (∑ j, (C j).cost) + T.card + k < r*h)
    (F : Data r → Prop) (compat : ∀ x, agrees C T x → F x) :
    survives h k F := by
  induction k generalizing C T F with
  | zero =>
    intro b
    obtain ⟨x, hx, hl, hb⟩ := completions C T (by omega) (by omega) b
    exact ⟨x, compat x hx, hl, hb⟩
  | succ k ih =>
    intro q
    cases q with
    | read i =>
      have count := Finset.card_insert_le i T
      refine ⟨false, ih C (insert i T) (by omega) _ ?_⟩
      intro x hx
      exact ⟨compat x ⟨fun j hj => hx.1 j (Finset.mem_insert_of_mem hj), hx.2⟩,
        hx.1 i (Finset.mem_insert_self _ _)⟩
    | ask j q =>
      obtain ⟨D,a,price,rule⟩ := refineCell (C j) q
      let C' : Fin r → Cell h := fun i => if i = j then D else C i
      have cost : (∑ i, (C' i).cost) = (∑ i, (C i).cost)+1 := by
        rw [← Finset.add_sum_erase _ (fun i => (C' i).cost) (Finset.mem_univ j),
          ← Finset.add_sum_erase _ (fun i => (C i).cost) (Finset.mem_univ j)]
        have eq : (∑ i ∈ Finset.univ.erase j, (C' i).cost) =
            ∑ i ∈ Finset.univ.erase j, (C i).cost := by
          apply Finset.sum_congr rfl
          intro i hi
          simp only [C', if_neg (Finset.mem_erase.mp hi).1]
        rw [eq]
        simp only [C', if_pos rfl, price]
        omega
      refine ⟨a, ih C' T (by omega) _ ?_⟩
      intro x hx
      have d := hx.2 j
      simp only [C', if_pos rfl] at d
      refine ⟨compat x ⟨hx.1, ?_⟩, (rule _ d).2⟩
      intro i
      by_cases e : i = j
      · subst i
        exact (rule _ d).1
      · simpa only [C', if_neg e] using hx.2 i

theorem bitLower (h r k : Nat) (size : 2*(r*h) ≤ 2^h) (budget : k < r*h) :
    survives (r := r) h k (fun _ => True) := by
  have pos : 0 < h := Nat.pos_of_ne_zero (by intro e; simp [e] at budget)
  have width : 1 < 2^h := by simpa using Nat.pow_lt_pow_right (a := 2) (by decide) pos
  let cell : Cell h := {
    cost := 0
    accepts := fun _ => True
    base := ⟨⟨false,0,1⟩, ⟨Nat.two_pow_pos _, width, by decide⟩, rfl, trivial⟩
    code := fun _ _ => ⟨fun _ => 0, fun _ => by simp, fun _ _ _ => trivial⟩
  }
  exact adaptive size k (fun _ => cell) ∅ (by simpa [cell] using budget)
    _ (fun _ _ => trivial)

#print axioms bitLower

end EndpointBits
