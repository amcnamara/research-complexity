import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Logic.Equiv.Basic

namespace PortInspection

/- Each partition of the print can be indexed by permutations on the
starting rows. The transition indices are the previous permutation
after the inverse of the current one. -/
section Layers

variable {I A : Type}

def readings (a b : I → Equiv.Perm A) (i : I) (x : A) := b i (a i x)

theorem recoverFirst {a a' b : I → Equiv.Perm A}
    (h : readings a b = readings a' b) : a = a' := by
  funext i
  apply Equiv.ext
  exact fun x => (b i).injective (congrFun (congrFun h i) x)

theorem recoverSecond {a b b' : I → Equiv.Perm A}
    (h : readings a b = readings a b') : b = b' := by
  funext i
  apply Equiv.ext
  intro x
  obtain ⟨y, rfl⟩ := (a i).surjective x
  exact congrFun (congrFun h i) y

theorem step (prev now val : Equiv.Perm A) (row z v : A) :
    (prev (now.symm z) = prev row ∧ val z = v) ↔
    (z = now row ∧ val (now row) = v) := by
  rw [prev.injective.eq_iff, Equiv.symm_apply_eq]
  constructor <;> rintro ⟨rfl, h⟩ <;> exact ⟨rfl, h⟩

end Layers

/- A deterministic tree can use arbitrary functions of one block and
can also consult a tag. The tag may depend on the whole input. In
the application it describes positive membership probes on the run. -/
inductive Tree (X T R : Type) where
  | done : R → Tree X T R
  | query : Bool → (X → Bool) → (Bool → Tree X T R) → Tree X T R
  | tag : (T → Bool) → (Bool → Tree X T R) → Tree X T R

namespace Tree

variable {X T R : Type}

def run (x : Bool → X) (t : T) : Tree X T R → R
  | done r => r
  | query i f next => run x t (next (f (x i)))
  | tag f next => run x t (next (f t))

def cost (b : Bool) (x : Bool → X) (t : T) : Tree X T R → ℕ
  | done _ => 0
  | query i f next =>
    cost b x t (next (f (x i))) + if i = b then 1 else 0
  | tag f next => cost b x t (next (f t))

/-- Least significant digit first. Trailing zeros require no delimiter. -/
def tape (b : Bool) (x : Bool → X) (t : T) : Tree X T R → ℕ
  | done _ => 0
  | query i f next =>
    let r := tape b x t (next (f (x i)))
    if i = b then 2*r + (f (x i)).toNat else r
  | tag f next => tape b x t (next (f t))

theorem fits (b : Bool) (x : Bool → X) (t : T) (q : Tree X T R) :
    tape b x t q < 2 ^ cost b x t q := by
  induction q with
  | done r => simp [tape, cost]
  | tag f next ih => exact ih (f t)
  | query i f next ih =>
    have h := ih (f (x i))
    simp only [tape, cost]
    by_cases e : i = b
    · rw [if_pos e, if_pos e, pow_succ]
      have hbit : (f (x i)).toNat ≤ 1 := by cases f (x i) <;> decide
      omega
    · simpa only [if_neg e, Nat.add_zero] using h

theorem replay (b : Bool) {x y : Bool → X} {t : T}
    (known : x (!b) = y (!b)) (q : Tree X T R)
    (same : tape b x t q = tape b y t q) : run x t q = run y t q := by
  induction q with
  | done r => rfl
  | tag f next ih => exact ih (f t) same
  | query i f next ih =>
    simp only [tape] at same
    simp only [run]
    by_cases e : i = b
    · rw [if_pos e, if_pos e] at same
      cases hx : f (x i) <;> cases hy : f (y i) <;>
        rw [hx, hy] at same <;> simp at same
      · exact ih false (by omega)
      · omega
      · omega
      · exact ih true (by omega)
    · have eq : i = !b := by cases b <;> cases i <;> simp_all
      have xy : f (x i) = f (y i) := by rw [eq, known]
      rw [if_neg e, if_neg e, xy] at same
      rw [xy]
      exact ih _ same

/-- Capacity bound for arbitrary subsets D of the inputs. The rank
names a possible port assignment at the observed leaf. Knowing one
block in addition must identify the input, as in the permutation case. -/
theorem capacity {D : Type} [Fintype X] [Fintype D] [Fintype T]
    (q : Tree X T R) (data : D → Bool → X) (info : D → T)
    (p M : ℕ) (rank : D → Fin M)
    (budget : ∀ d, cost false (data d) (info d) q +
        cost true (data d) (info d) q ≤ p)
    (unique : ∀ d e i, data d i = data e i → info d = info e →
        run (data d) (info d) q = run (data e) (info e) q →
        rank d = rank e → d = e) :
    Fintype.card D ≤ 2 * (Fintype.card X *
        (Fintype.card T * (2^(p/2) * M))) := by
  let side (d : D) : Bool :=
    if cost true (data d) (info d) q ≤ p/2 then true else false
  have small (d : D) : cost (side d) (data d) (info d) q ≤ p/2 := by
    have h := budget d
    unfold side
    split <;> omega
  let bits (d : D) : Fin (2^(p/2)) :=
    ⟨tape (side d) (data d) (info d) q,
      (fits _ _ _ _).trans_le (Nat.pow_le_pow_right (by decide) (small d))⟩
  let encode (d : D) : Bool × X × T × Fin (2^(p/2)) × Fin M :=
    (side d, data d (!(side d)), info d, bits d, rank d)
  have one : Function.Injective encode := by
    intro d e h
    simp only [encode, Prod.mk.injEq] at h
    obtain ⟨heq, known, hi, hb, hr⟩ := h
    have eqt : tape (side d) (data d) (info d) q =
        tape (side e) (data e) (info e) q := congrArg Fin.val hb
    rw [heq] at known
    rw [heq, hi] at eqt
    apply unique d e (!(side e)) known hi _ hr
    rw [hi]
    exact replay (side e) known q eqt
  simpa only [Fintype.card_prod, Fintype.card_bool, Fintype.card_fin] using
    Fintype.card_le_of_injective encode one

end Tree

#print axioms recoverFirst
#print axioms recoverSecond
#print axioms step
#print axioms Tree.fits
#print axioms Tree.replay
#print axioms Tree.capacity

end PortInspection
