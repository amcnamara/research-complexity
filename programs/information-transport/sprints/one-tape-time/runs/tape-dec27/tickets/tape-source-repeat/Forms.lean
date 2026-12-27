import Selector

/-!
Conditional circuit lemma. The hypothesis supplies a bilinear algorithm,
including the Boolean costs of its transforms. Count the selected sums
and every Horner operation in the gate model of Adaptive.Circuit.
-/
namespace RepeatDonor
open Adaptive Finset
open scoped Classical
noncomputable section

variable {F : Type} [Field F] [Algebra Bit F] {n d L N m : ℕ}

structure Forms (B : Basis (Fin n) Bit F) (d L : ℕ) where
  left : F → Fin d → Bit
  right : F → Fin d → Bit
  back : (Fin d → Bit) →ₗ[Bit] F
  product : ∀ u v, u*v = back (fun i => left u i * right v i)
  multiply : ∀ {N} {s : Store N} {x y : Fin N → F}, (0 : Wire N) ∈ s →
    Has B s x → Has B s y → ∃ t, Build s L t ∧ Has B t (fun i => x i * y i)
  inputs : ∀ {N} {s : Store N} {x : Fin N → F}, (0 : Wire N) ∈ s →
    Has B s x → ∃ t, Build s L t ∧ ∀ i, (fun v => right (x v) i) ∈ t
  output : ∀ {N} {s : Store N} {x : Fin N → Fin d → Bit}, (0 : Wire N) ∈ s →
    (∀ i, (fun v => x v i) ∈ s) →
    ∃ t, Build s L t ∧ Has B t (fun v => back (x v))

variable {B : Basis (Fin n) Bit F} (f : Forms B d L)
    {s : Store N} {x : Fin N → F}

def pool (f : Forms B d L) (x : Fin N → F) (p : Fin d × (Fin m → Bit)) : Wire N :=
  fun v => ∑ i : Fin m, p.2 i * f.right (x v ^ i.val) p.1

def ready (f : Forms B d L) (s : Store N) (x : Fin N → F) (m : ℕ) :=
  ∀ p : Fin d × (Fin m → Bit), pool f x p ∈ s

include f in
theorem prepare (hz : (0 : Wire N) ∈ s) (hu : (1 : Wire N) ∈ s) (hx : Has B s x) (m : ℕ) :
    ∃ t, Build s (m*(2*L)) t ∧ Has B t (fun v => x v ^ m) ∧
      ∀ j < m, ∀ i, (fun v => f.right (x v ^ j) i) ∈ t := by
  induction m with
  | zero =>
    refine ⟨s,by rw [zero_mul]; exact .zero,?_,by simp⟩
    simpa using constHas B 1 hz hu
  | succ m ih =>
    obtain ⟨t,b,p,forms⟩ := ih
    obtain ⟨u,a,new⟩ := f.inputs (b.sub hz) p
    obtain ⟨v,c,mul⟩ := f.multiply (a.sub (b.sub hz)) (p.lift a.sub)
      (hx.lift (b.sub.trans a.sub))
    refine ⟨v,?_,?_,?_⟩
    · rw [show (m+1)*(2*L) = m*(2*L)+L+L by ring]
      exact (b.thenDo a).thenDo c
    · simpa only [pow_succ] using mul
    · intro j hj i
      rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hj) with rfl | lt
      · exact c.sub (new i)
      exact c.sub (a.sub (forms j lt i))

theorem allSums (hz : (0 : Wire N) ∈ s)
    (p : ∀ j < m, ∀ i, (fun v => f.right (x v ^ j) i) ∈ s) :
    ∃ t, Build s (d*2^m*(4*m)) t ∧ ready f t x m := by
  have one (z : Fin d × (Fin m → Bit)) (_ : z ∈ univ) (t : Store N) (st : s ⊆ t) :
      ∃ u, Build t (4*m) u ∧ pool f x z ∈ u := by
    let w (j : Fin m) : Wire N := fun v => z.2 j * f.right (x v ^ j.val) z.1
    have eq : pool f x z = ∑ j, w j := by funext v; simp [pool,w,sum_apply]
    rw [eq,show 4*m = 4*(univ : Finset (Fin m)).card by simp]
    apply wireSum _ _ (st hz)
    intro j _
    rcases binary (z.2 j) with zero | unit
    · simp only [w,zero,zero_mul]
      exact st hz
    · simp only [w,unit,one_mul]
      exact st (p _ j.isLt z.1)
  obtain ⟨t,b,h⟩ := batch univ _ (fun _ => 4*m) one
  refine ⟨t,?_,fun z => h z (mem_univ _)⟩
  simpa [Fintype.card_fun,Bit,ZMod.card] using b

theorem groupCost (hz : (0 : Wire N) ∈ s) (tab : ready f s x m) (a : Fin m → F) :
    ∃ t, Build s L t ∧ Has B t (evaluate a x) := by
  let w := fun v i => pool f x (i, fun j => f.left (a j) i) v
  have eq : evaluate a x = fun v => f.back (w v) := by
    funext v
    have e : w v = ∑ j : Fin m, fun i => f.left (a j) i * f.right (x v ^ j.val) i := by
      funext i
      simp [w,pool,sum_apply]
    rw [e,map_sum]
    exact sum_congr rfl fun j _ => f.product _ _
  rw [eq]
  exact f.output hz fun i => tab (i, fun j => f.left (a j) i)

end
end RepeatDonor
#print axioms RepeatDonor.prepare
#print axioms RepeatDonor.allSums
#print axioms RepeatDonor.groupCost
